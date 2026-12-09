"""Phase 3: Transkription mit Fachbegriffen von den Folien als Hinweis für Whisper.

Das Audio wird an den Folienwechseln aufgeteilt. Jeder Teil wird mit den
Fachbegriffen genau der Folie transkribiert, die in diesem Zeitraum zu sehen war
(faster-whisper-Option "hotwords"). Ergebnis: data/transcripts/<id>.<modell>-hints.json

Auswahl der Hinweise:
- nur seltene Wörter (laut wordfreq) und Abkürzungen; häufige Wörter kennt Whisper ohnehin
- Wörter, bei denen die OCR unsicher war, werden nur genommen, wenn sie ein bekanntes
  Wort sind oder auf einer anderen Folie sicher gelesen wurden (sonst wohl ein Lesefehler)
- unbekannte Wörter werden korrigiert, wenn ein fehlender Umlaut ergänzt wird
  ("Primarschlüssel" -> "Primärschlüssel") oder ein sehr ähnliches bekanntes Wort
  auf den Folien derselben Vorlesung steht ("Normaltorm" -> "Normalform")
- Reihenfolge bei Platzmangel: Abkürzungen, Substantive, dann übrige Wörter

Qualitätskontrolle je Folie: Die Folie wird erneut transkribiert (ohne Hinweise,
mit etwas Zufall bzw. ohne VAD-Filter) und das Ergebnis mit den wenigsten Problemen
behalten, wenn
- Whisper in eine Schleife gerät ("der Logmanager, der Logmanager, ..."),
- insgesamt zu wenige Wörter pro Sekunde erkannt werden (ein größerer Teil fehlt) oder
- ein Satz mitten im Satz abbricht und danach eine Pause folgt
  ("..., bedeutet, dass jedes" + 7 s ohne Text): dort fehlt Gesprochenes.

Beispiele:
    python src/transcribe_hints.py dCqkA1jC3UI
    python src/transcribe_hints.py dCqkA1jC3UI --nur-hinweise   # nur die Hinweise anzeigen
"""
import argparse
import json
import os
import re
import time
from pathlib import Path

from faster_whisper import WhisperModel, decode_audio
from wordfreq import zipf_frequency

from evaluate_terms import ACRONYM, WORD, extract_terms, repeated_phrases
from transcribe import fmt, pick_device

RAW_DIR = Path("data/raw")
SLIDE_DIR = Path("data/slides")
TRANSCRIPT_DIR = Path("data/transcripts")
SAMPLE_RATE = 16000
MAX_HINT_CHARS = 250  # Hinweise kurz halten: sie teilen sich den Platz mit dem vorherigen Text
PAD_S = 3.0  # Sekunden Überlappung vor und nach jeder Folie, damit Sätze am Folienwechsel nicht zerschnitten werden
RARE_ZIPF = 3.5  # Wörter mit höherer Häufigkeit (Zipf-Skala 0-8) gelten als Alltagswörter
UMLAUTS = {"a": "ä", "o": "ö", "u": "ü", "A": "Ä", "O": "Ö", "U": "Ü"}
CPU_THREADS = max(4, (os.cpu_count() or 8) // 2)  # etwa die Zahl der echten Kerne (faster-whisper nutzt sonst nur 4)
MIN_WORDS_PER_S = 1.0  # weniger Wörter pro Sekunde: wahrscheinlich fehlt ein Teil (normal sind etwa 2,5)
CHECK_MIN_S = 10       # kürzere Folien werden nicht auf Lücken geprüft
CUT_GAP_S = 3.0        # Pause nach einem abgebrochenen Satz, ab der Text als fehlend gilt
SENTENCE_END = (".", "!", "?", ":")
# Versuche je Folie, bis das Ergebnis unauffällig ist (temperature None = Standard von faster-whisper)
ATTEMPTS = (
    {"use_hints": True, "temperature": None, "vad": True, "label": "mit Hinweisen"},
    {"use_hints": False, "temperature": None, "vad": True, "label": "ohne Hinweise"},
    {"use_hints": True, "temperature": 0.4, "vad": True, "label": "mit Hinweisen und etwas Zufall"},
    {"use_hints": True, "temperature": None, "vad": False, "label": "mit Hinweisen, ohne VAD-Filter"},
)


def freq(word: str) -> float:
    return zipf_frequency(word, "de")


def repair_umlauts(term: str) -> str:
    """Ergänzt einen fehlenden Umlaut, wenn das Wort unbekannt ist, die Variante aber bekannt."""
    for i, ch in enumerate(term):
        if ch in UMLAUTS:
            candidate = term[:i] + UMLAUTS[ch] + term[i + 1:]
            if freq(candidate) > 0:
                return candidate
    return term


def edit_distance(a: str, b: str) -> int:
    """Anzahl der Zeichen, die eingefügt, gelöscht oder ersetzt werden müssen (Levenshtein)."""
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        cur = [i]
        for j, cb in enumerate(b, start=1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def closest_known(term: str, vocab: set[str]) -> str | None:
    """Sehr ähnliches bekanntes Wort von den Folien (z. B. "Normaltorm" -> "Normalform").
    Ein Wort, das im Begriff enthalten ist, zählt nicht: "Multiplizitäten" bleibt so."""
    max_dist = 1 if len(term) < 8 else 2
    best, best_dist = None, max_dist + 1
    for word in vocab:
        if abs(len(word) - len(term)) > max_dist or word.lower() in term.lower():
            continue
        if word.replace("-", "").lower() == term.replace("-", "").lower():
            continue  # nur andere Schreibweise ("Kindtabelle" / "Kind-Tabelle"), kein Lesefehler
        dist = edit_distance(term.lower(), word.lower())
        if dist < best_dist:
            best, best_dist = word, dist
    return best


def fix_ocr(term: str, vocab: set[str]) -> str:
    """Korrigiert unbekannte Wörter, die wahrscheinlich Lesefehler der OCR sind."""
    if ACRONYM.fullmatch(term) or freq(term) > 0 or any(ch.isdigit() for ch in term):
        return term  # Abkürzungen, bekannte Wörter und Namen wie "Klasse1" bleiben unverändert
    repaired = repair_umlauts(term)
    if repaired != term:
        return repaired
    return closest_known(term, vocab) or term


def prepare_lecture(slides: list[dict]) -> dict:
    """Was für die Auswahl der Hinweise über die ganze Vorlesung bekannt sein muss."""
    confirmed, vocab = set(), set()
    for s in slides:
        text = s.get("text", "")
        # Begriffe, die auf mindestens einer Folie sicher gelesen wurden
        confirmed |= extract_terms(text) - set(s.get("low_conf_words", []))
        # bekannte Wörter der Vorlesung als Vorlage für Korrekturen
        vocab |= {w.strip("-") for w in WORD.findall(text) if len(w) >= 4 and freq(w.strip("-")) > 0}
    return {"confirmed": confirmed, "vocab": vocab}


def priority(term: str) -> tuple:
    """Zuerst Abkürzungen, dann Substantive (großgeschrieben), dann der Rest; jeweils kurze zuerst."""
    return (not ACRONYM.fullmatch(term), term[0].islower(), len(term), term)


def select_terms(slide: dict, lecture: dict) -> list[str]:
    """Fachbegriffe einer Folie, die sich als Hinweis eignen."""
    unsure = set(slide.get("low_conf_words", []))
    selected = set()
    for term in extract_terms(slide.get("text", "")):
        is_acronym = ACRONYM.fullmatch(term) is not None
        if term in unsure and term not in lecture["confirmed"] and (is_acronym or freq(term) == 0):
            continue  # unsicher gelesen und unbekannt: wahrscheinlich ein Lesefehler der OCR
        term = fix_ocr(term, lecture["vocab"])
        if is_acronym or freq(term) < RARE_ZIPF:
            selected.add(term)
    return sorted(selected, key=priority)


def build_hints(slide: dict, lecture: dict) -> str:
    """Hinweistext für Whisper, höchstens MAX_HINT_CHARS Zeichen."""
    hints = ""
    for term in select_terms(slide, lecture):
        if len(hints) + len(term) + 2 > MAX_HINT_CHARS:
            break
        hints = f"{hints}, {term}" if hints else term
    return hints


def load_whisper(model_size: str) -> WhisperModel:
    """Lädt das Whisper-Modell; auf der CPU mit allen echten Kernen."""
    device, compute_type = pick_device()
    print(f"Modell: {model_size} | Gerät: {device} ({compute_type}) | {CPU_THREADS} CPU-Threads | mit Folienhinweisen")
    return WhisperModel(model_size, device=device, compute_type=compute_type, cpu_threads=CPU_THREADS)


def find_audio(video_id: str) -> Path:
    for path in RAW_DIR.glob(f"{video_id}.*"):
        if not path.name.endswith(".meta.json"):
            return path
    raise FileNotFoundError(f"Keine Audiodatei für {video_id} in {RAW_DIR}")


def transcribe_clip(model, clip, clip_start: float, start: float, end: float,
                    language: str, hints: str, attempt: dict) -> list[dict]:
    """Ein Transkriptionsversuch für eine Folie. Ergebnis: Segmente in Video-Zeit."""
    options = {"temperature": attempt["temperature"]} if attempt["temperature"] is not None else {}
    result, _ = model.transcribe(clip, language=language, vad_filter=attempt["vad"],
                                 hotwords=(hints or None) if attempt["use_hints"] else None,
                                 condition_on_previous_text=False,  # verhindert, dass sich Fehler fortsetzen
                                 word_timestamps=True, **options)
    segments = []
    for seg in result:
        # Wortgenau zuschneiden: nur Wörter behalten, deren Mitte im Zeitraum dieser Folie liegt.
        # Wörter aus der Überlappung gehören zur Nachbarfolie und werden dort transkribiert.
        words = [w for w in (seg.words or []) if start <= clip_start + (w.start + w.end) / 2 < end]
        if words:
            segments.append({"start": round(clip_start + words[0].start, 2),
                             "end": round(clip_start + words[-1].end, 2),
                             "text": "".join(w.word for w in words).strip()})
    return segments


def count_cuts(segments: list[dict]) -> int:
    """Sätze, die mitten im Satz abbrechen und nach denen eine Pause folgt: dort fehlt Text."""
    return sum(1 for prev, nxt in zip(segments, segments[1:])
               if nxt["start"] - prev["end"] >= CUT_GAP_S
               and not prev["text"].strip().endswith(SENTENCE_END))


def find_problems(segments: list[dict], start: float, end: float) -> tuple[bool, int, int]:
    """(Lücke?, Anzahl Satzabbrüche, Anzahl Wiederholungen): alles deutet auf einen Fehler von Whisper hin."""
    text = " ".join(s["text"] for s in segments)
    duration = end - start
    gap = duration >= CHECK_MIN_S and len(re.findall(r"\w+", text)) / duration < MIN_WORDS_PER_S
    return gap, count_cuts(segments), repeated_phrases(text)


def problem_count(problems: tuple[bool, int, int]) -> int:
    gap, cuts, repeats = problems
    return int(gap) + cuts + repeats


def describe(problems: tuple[bool, int, int]) -> str:
    gap, cuts, repeats = problems
    parts = (["Lücke"] if gap else []) + [f"{cuts} Satzabbruch/-brüche", f"{repeats} Wiederholung(en)"]
    return ", ".join(parts)


def transcribe_slide(model, clip, clip_start: float, start: float, end: float,
                     language: str, hints: str) -> tuple[list[dict], int]:
    """Transkribiert eine Folie; bei Auffälligkeiten weitere Versuche. Gibt das beste Ergebnis zurück."""
    best = None
    for number, attempt in enumerate(ATTEMPTS, start=1):
        segments = transcribe_clip(model, clip, clip_start, start, end, language, hints, attempt)
        problems = find_problems(segments, start, end)
        if best is None or problem_count(problems) < problem_count(best[0]):
            best = (problems, segments, number)
        if problem_count(problems) == 0:
            break
        print(f"  ! Versuch {number} ({attempt['label']}): {describe(problems)}")
    problems, segments, number = best
    if number > 1 or problem_count(problems) > 0:
        print(f"  -> behalten: Versuch {number}"
              + (f" (bleibt: {describe(problems)})" if problem_count(problems) > 0 else ""))
    return segments, number


def transcribe_with_hints(model, video_id: str, language: str = "de") -> dict:
    slides = json.loads((SLIDE_DIR / f"{video_id}.slides.json").read_text(encoding="utf-8"))
    lecture = prepare_lecture(slides)
    audio = decode_audio(str(find_audio(video_id)), sampling_rate=SAMPLE_RATE)
    duration = len(audio) / SAMPLE_RATE

    start_time = time.time()
    segments, retried = [], 0
    for i, slide in enumerate(slides):
        start = 0.0 if i == 0 else slide["start"]
        end = duration if i == len(slides) - 1 else slide["end"]
        if end - start < 1:  # kürzer als 1 Sekunde: nichts zu transkribieren
            continue
        # Etwas mehr Audio als die Folie selbst transkribieren, damit Sätze am Rand vollständig sind
        clip_start = max(0.0, start - PAD_S)
        clip_end = min(duration, end + PAD_S)
        clip = audio[int(clip_start * SAMPLE_RATE):int(clip_end * SAMPLE_RATE)]

        hints = build_hints(slide, lecture)
        print(f"\nFolie {slide.get('number') or slide['slide_id']}  [{fmt(start)} - {fmt(end)}]  "
              f"Hinweise: {hints[:90]}{'...' if len(hints) > 90 else ''}")

        slide_segments, attempt = transcribe_slide(model, clip, clip_start, start, end, language, hints)
        retried += attempt > 1
        for seg in slide_segments:
            print(f"  [{fmt(seg['start'])}] {seg['text']}")
        segments.extend(slide_segments)

    return {
        "source": str(find_audio(video_id)),
        "hints": "Fachbegriffe je Folie",
        "language": language,
        "audio_duration_s": round(duration, 1),
        "processing_s": round(time.time() - start_time, 1),
        "slides_retried": retried,
        "segments": segments,
    }


def show_hints(video_id: str) -> None:
    """Zeigt die Hinweise je Folie, ohne zu transkribieren (schnelle Kontrolle)."""
    slides = json.loads((SLIDE_DIR / f"{video_id}.slides.json").read_text(encoding="utf-8"))
    lecture = prepare_lecture(slides)
    for slide in slides:
        hints = build_hints(slide, lecture)
        fixes = []
        for term in sorted(extract_terms(slide.get("text", ""))):
            fixed = fix_ocr(term, lecture["vocab"])
            if fixed != term:
                fixes.append(f"{term} -> {fixed}")
        print(f"\nFolie {slide.get('number') or slide['slide_id']:>2}  Hinweise: {hints}")
        if fixes:
            print(f"          korrigiert: {', '.join(fixes)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transkription mit Folienhinweisen")
    parser.add_argument("video_ids", nargs="+")
    parser.add_argument("--model", default="small")
    parser.add_argument("--language", default="de")
    parser.add_argument("--nur-hinweise", action="store_true",
                        help="nur die Hinweise je Folie anzeigen, nicht transkribieren")
    args = parser.parse_args()

    if args.nur_hinweise:
        for video_id in args.video_ids:
            print(f"\n{'=' * 60}\n{video_id}\n{'=' * 60}")
            show_hints(video_id)
        raise SystemExit

    model = load_whisper(args.model)

    for video_id in args.video_ids:
        print(f"\n{'=' * 60}\n{video_id}\n{'=' * 60}")
        data = transcribe_with_hints(model, video_id, args.language)
        data["model"] = args.model
        out = TRANSCRIPT_DIR / f"{video_id}.{args.model}-hints.json"
        out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        ratio = data["processing_s"] / max(data["audio_duration_s"], 1)
        print(f"\nFertig: {out} | Rechenzeit {fmt(data['processing_s'])} | Faktor {ratio:.2f}"
              f" | Folien wiederholt: {data['slides_retried']}")
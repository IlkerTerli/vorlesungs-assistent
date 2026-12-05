"""Phase 3: Transkription mit Fachbegriffen von den Folien als Hinweis für Whisper.

Das Audio wird an den Folienwechseln aufgeteilt. Jeder Teil wird mit den
Fachbegriffen genau der Folie transkribiert, die in diesem Zeitraum zu sehen war
(faster-whisper-Option "hotwords"). Ergebnis: data/transcripts/<id>.<modell>-hints.json

Beispiel:
    python src/transcribe_hints.py dCqkA1jC3UI
"""
import argparse
import json
import time
from pathlib import Path

from faster_whisper import WhisperModel, decode_audio

from evaluate_terms import ACRONYM, extract_terms
from transcribe import fmt, pick_device

RAW_DIR = Path("data/raw")
SLIDE_DIR = Path("data/slides")
TRANSCRIPT_DIR = Path("data/transcripts")
SAMPLE_RATE = 16000
MAX_HINT_CHARS = 250  # Hinweise kurz halten: sie teilen sich den Platz mit dem vorherigen Text
PAD_S = 3.0  # Sekunden Überlappung vor und nach jeder Folie, damit Sätze am Folienwechsel nicht zerschnitten werden


def build_hints(slide: dict) -> str:
    """Fachbegriffe einer Folie als Hinweistext: zuerst Abkürzungen, dann lange Wörter."""
    terms = extract_terms(slide.get("text", ""))
    ordered = sorted(terms, key=lambda t: (not ACRONYM.fullmatch(t), -len(t)))
    hints = ""
    for term in ordered:
        if len(hints) + len(term) + 2 > MAX_HINT_CHARS:
            break
        hints = f"{hints}, {term}" if hints else term
    return hints


def find_audio(video_id: str) -> Path:
    for path in RAW_DIR.glob(f"{video_id}.*"):
        if not path.name.endswith(".meta.json"):
            return path
    raise FileNotFoundError(f"Keine Audiodatei für {video_id} in {RAW_DIR}")


def transcribe_with_hints(model, video_id: str, language: str = "de") -> dict:
    slides = json.loads((SLIDE_DIR / f"{video_id}.slides.json").read_text(encoding="utf-8"))
    audio = decode_audio(str(find_audio(video_id)), sampling_rate=SAMPLE_RATE)
    duration = len(audio) / SAMPLE_RATE

    start_time = time.time()
    segments = []
    for i, slide in enumerate(slides):
        start = 0.0 if i == 0 else slide["start"]
        end = duration if i == len(slides) - 1 else slide["end"]
        # Etwas mehr Audio als die Folie selbst transkribieren, damit Sätze am Rand vollständig sind
        clip_start = max(0.0, start - PAD_S)
        clip_end = min(duration, end + PAD_S)
        clip = audio[int(clip_start * SAMPLE_RATE):int(clip_end * SAMPLE_RATE)]
        if end - start < 1:  # kürzer als 1 Sekunde: nichts zu transkribieren
            continue

        hints = build_hints(slide)
        print(f"\nFolie {slide.get('number') or slide['slide_id']}  [{fmt(start)} - {fmt(end)}]  "
              f"Hinweise: {hints[:90]}{'...' if len(hints) > 90 else ''}")

        result, _ = model.transcribe(clip, language=language, vad_filter=True,
                                     hotwords=hints or None, word_timestamps=True)
        for seg in result:
            # Wortgenau zuschneiden: nur Wörter behalten, deren Mitte im Zeitraum dieser Folie liegt.
            # Wörter aus der Überlappung gehören zur Nachbarfolie und werden dort transkribiert.
            words = [w for w in (seg.words or [])
                     if start <= clip_start + (w.start + w.end) / 2 < end]
            if not words:
                continue
            text = "".join(w.word for w in words).strip()
            seg_start, seg_end = clip_start + words[0].start, clip_start + words[-1].end
            segments.append({"start": round(seg_start, 2), "end": round(seg_end, 2), "text": text})
            print(f"  [{fmt(seg_start)}] {text}")

    return {
        "source": str(find_audio(video_id)),
        "hints": "Fachbegriffe je Folie",
        "language": language,
        "audio_duration_s": round(duration, 1),
        "processing_s": round(time.time() - start_time, 1),
        "segments": segments,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transkription mit Folienhinweisen")
    parser.add_argument("video_ids", nargs="+")
    parser.add_argument("--model", default="small")
    parser.add_argument("--language", default="de")
    args = parser.parse_args()

    device, compute_type = pick_device()
    print(f"Modell: {args.model} | Gerät: {device} ({compute_type})")
    model = WhisperModel(args.model, device=device, compute_type=compute_type)

    for video_id in args.video_ids:
        print(f"\n{'=' * 60}\n{video_id}\n{'=' * 60}")
        data = transcribe_with_hints(model, video_id, args.language)
        data["model"] = args.model
        out = TRANSCRIPT_DIR / f"{video_id}.{args.model}-hints.json"
        out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        ratio = data["processing_s"] / max(data["audio_duration_s"], 1)
        print(f"\nFertig: {out} | Rechenzeit {fmt(data['processing_s'])} | Faktor {ratio:.2f}")
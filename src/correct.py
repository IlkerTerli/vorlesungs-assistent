"""Folien-gestützte Nachkorrektur des Transkripts.

Die Folien helfen zweimal: vorher als Hinweise für Whisper, nachher als Vorlage
für die Korrektur typischer Fehler, die Whisper trotz Hinweisen macht:

1. Doppelte Wörter an Segment- und Foliengrenzen ("Diese | Diese Verbindungstabelle").
2. Feste Begriffe aus Großbuchstaben-Wörtern, die auf den Folien nebeneinander stehen,
   einheitlich schreiben ("ON, DELETE" -> "ON DELETE", "SET 0" -> "SET NULL").
3. Auf Folien mit NULL: allein stehende "0" als NULL schreiben
   ("auf 0 gesetzt" -> "auf NULL gesetzt"). "0." und Zahlen wie "0,5" bleiben.
4. Abkürzungen mit Ziffern von den Folien ("IDEF1X"): sehr ähnliche Wörter im
   Transkript ("Idefix", "IDEFXX") werden ersetzt.

Beispiel (schreibt data/transcripts/<id>.<variante>-korr.json):
    python src/correct.py ySidRjdu7tM Fwy8igvfOuo --variant large-v3-turbo-hints
"""
import argparse
import json
import re
from pathlib import Path

from transcribe_hints import edit_distance

TRANSCRIPT_DIR = Path("data/transcripts")
SLIDE_DIR = Path("data/slides")
UPPER_PAIR = re.compile(r"\b([A-Z]{2,})[ \t]+(?=([A-Z]{2,})\b)")   # z. B. "ON DELETE", "SET NULL"
DIGIT_ACRONYM = re.compile(r"\b[A-Z]{2,}\d[A-Z0-9]*\b")              # z. B. "IDEF1X"
LONE_ZERO = re.compile(r"(?<![\d.,])\b0\b(?![.,]?\d)(?!\.)")        # "0", aber nicht "0." oder "0,5"


def lecture_rules(slides: list[dict]) -> dict:
    """Was aus den Folien der ganzen Vorlesung für die Korrektur gebraucht wird."""
    pairs, digit_terms = set(), set()
    for s in slides:
        text = s.get("text", "")
        pairs |= set(UPPER_PAIR.findall(text))
        digit_terms |= set(DIGIT_ACRONYM.findall(text))
    return {"pairs": pairs, "digit_terms": digit_terms}


def slide_at(slides: list[dict], t: float) -> dict | None:
    for i, s in enumerate(slides):
        end = float("inf") if i == len(slides) - 1 else s["end"]
        if (0.0 if i == 0 else s["start"]) <= t < end:
            return s
    return None


def fix_text(text: str, slide: dict | None, rules: dict) -> str:
    # 1) direkt wiederholte Wörter innerhalb eines Segments ("Diese Diese", "NO, NO ACTION").
    #    Mit Komma dazwischen nur bei Großbuchstaben-Begriffen: "ändern müssen, müssen wir" ist richtig.
    text = re.sub(r"\b(\w{4,})\s+\1\b", r"\1", text, flags=re.IGNORECASE)
    text = re.sub(r"\b([A-Z]{2,})[,\s]+\1\b", r"\1", text)
    # 2) feste Begriffe von den Folien ("ON, DELETE" -> "ON DELETE", "SET 0" -> "SET NULL")
    for first, second in rules["pairs"]:
        text = re.sub(rf"\b{first}[\s,\-]*{second}\b", f"{first} {second}", text)
        if second == "NULL":
            text = re.sub(rf"\b{first}[\s,\-]*0\b(?![.,]?\d)", f"{first} NULL", text)
    # 3) NULL statt 0 auf Folien, auf denen NULL steht
    if slide and (match := re.search(r"\bnull\b", slide.get("text", ""), flags=re.IGNORECASE)):
        null = match.group(0)
        text = LONE_ZERO.sub(null, text)
        text = re.sub(r"\bNull\b", null, text)
    # 4) Abkürzungen mit Ziffern ("Idefix" -> "IDEF1X")
    for term in rules["digit_terms"]:
        def replace(m, term=term):
            word = m.group(0)
            return term if word != term and edit_distance(word.lower(), term.lower()) <= 1 else word
        text = re.sub(r"\b[A-Za-z0-9]{%d,%d}\b" % (len(term) - 1, len(term) + 1), replace, text)
    return text


def correct_transcript(segments: list[dict], slides: list[dict]) -> tuple[list[dict], list[tuple]]:
    """Gibt die korrigierten Segmente und die Liste der Änderungen (Zeit, vorher, nachher) zurück."""
    rules = lecture_rules(slides)
    corrected, changes = [], []
    for seg in segments:
        text = seg["text"]
        # Wort an der Grenze doppelt: "... Auf" | "Auf der ersten ..." -> zweites "Auf" entfernen.
        # Endet das vorige Segment mit einem Satzende, ist es ein neuer Satz ("Dateien. | Dateien können").
        if corrected and not corrected[-1]["text"].rstrip().endswith((".", "!", "?")):
            prev_last = re.findall(r"\w+", corrected[-1]["text"])
            words = text.split(maxsplit=1)
            if (prev_last and words and seg["start"] - corrected[-1]["end"] < 1.5
                    and re.sub(r"\W", "", words[0]).lower() == prev_last[-1].lower()):
                text = words[1] if len(words) > 1 else ""
        slide = slide_at(slides, (seg["start"] + seg["end"]) / 2)
        text = fix_text(text, slide, rules)
        if text != seg["text"]:
            changes.append((seg["start"], seg["text"], text))
        if text.strip():
            corrected.append({**seg, "text": text})
    return corrected, changes


if __name__ == "__main__":
    from transcribe import fmt

    parser = argparse.ArgumentParser(description="Folien-gestützte Nachkorrektur")
    parser.add_argument("video_ids", nargs="+")
    parser.add_argument("--variant", default="large-v3-turbo-hints")
    args = parser.parse_args()

    for video_id in args.video_ids:
        data = json.loads((TRANSCRIPT_DIR / f"{video_id}.{args.variant}.json").read_text(encoding="utf-8"))
        slides = json.loads((SLIDE_DIR / f"{video_id}.slides.json").read_text(encoding="utf-8"))
        data["segments"], changes = correct_transcript(data["segments"], slides)
        out = TRANSCRIPT_DIR / f"{video_id}.{args.variant}-korr.json"
        out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\n{video_id}: {len(changes)} Änderungen -> {out}")
        for t, before, after in changes:
            print(f"  [{fmt(t)}] {before}\n           -> {after}")
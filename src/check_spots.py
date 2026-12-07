"""Phase 4: Stichprobe an bekannten schwierigen Stellen.

Die Fachbegriff-Trefferquote zählt alle Wörter der Folien, auch Alltagswörter und
OCR-Fehler. Deshalb prüfen wir zusätzlich gezielt Stellen, an denen ein schwieriger
Fachbegriff gesprochen wird: Steht er im Transkript (etwa +/- 8 Sekunden)?
Die Stellen stehen in eval/stichproben.csv und können dort ergänzt werden.
Mehrere gleichwertige Schreibweisen werden mit "|" getrennt (z. B. "nullten|0. Normalform").

Zusätzlich wird je Variante gezählt, wie oft Whisper Wortgruppen direkt wiederholt
(Schleife) und wie oft im Transkript eine Lücke von mehr als GAP_S Sekunden ist
(fehlender Text).

Beispiel:
    python src/check_spots.py --variants small small-hints-v1 small-hints
    python src/check_spots.py --variants small-hints --details   # Transkripttext anzeigen
"""
import argparse
import csv
import json
import re
from pathlib import Path

from evaluate_terms import repeated_phrases

TRANSCRIPT_DIR = Path("data/transcripts")
SPOT_FILE = Path("eval/stichproben.csv")
RESULT_FILE = Path("results/stichproben.csv")
WINDOW_S = 8  # Sekunden vor und nach der angegebenen Zeit
GAP_S = 8     # längere Pausen zwischen zwei Segmenten gelten als Lücke


def to_seconds(text: str) -> float:
    """"mm:ss" oder "hh:mm:ss" in Sekunden."""
    seconds = 0.0
    for part in text.strip().split(":"):
        seconds = seconds * 60 + float(part)
    return seconds


def compact(text: str) -> str:
    """Nur Buchstaben und Ziffern, klein: "SET NULL", "SETNULL" und "Set-Null" gelten als gleich."""
    return re.sub(r"[^a-z0-9äöüß]", "", text.lower())


def text_around(segments: list[dict], t: float) -> str:
    return " ".join(s["text"] for s in segments
                    if s["end"] > t - WINDOW_S and s["start"] < t + WINDOW_S)


def count_gaps(segments: list[dict]) -> int:
    return sum(1 for a, b in zip(segments, segments[1:]) if b["start"] - a["end"] > GAP_S)


def load_segments(video_id: str, variant: str) -> list[dict] | None:
    path = TRANSCRIPT_DIR / f"{video_id}.{variant}.json"
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))["segments"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Stichprobe an bekannten schwierigen Stellen")
    parser.add_argument("--variants", nargs="+", default=["small", "small-hints"])
    parser.add_argument("--details", action="store_true", help="Transkripttext an jeder Stelle anzeigen")
    args = parser.parse_args()

    with SPOT_FILE.open(encoding="utf-8") as f:
        spots = list(csv.DictReader(f, delimiter=";"))

    cache, score, rows = {}, {v: 0 for v in args.variants}, []
    print(f"{'Video':<12} {'Zeit':>5}  {'Begriff':<22}" + "".join(f"{v:>22}" for v in args.variants))
    for spot in spots:
        t = to_seconds(spot["zeit"])
        marks, texts = [], []
        for variant in args.variants:
            key = (spot["video_id"], variant)
            if key not in cache:
                cache[key] = load_segments(*key)
            segments = cache[key]
            if segments is None:
                marks.append("fehlt")
                continue
            text = text_around(segments, t)
            ok = any(compact(term) in compact(text) for term in spot["begriff"].split("|"))
            score[variant] += ok
            marks.append("ja" if ok else "-")
            texts.append((variant, text))
        print(f"{spot['video_id']:<12} {spot['zeit']:>5}  {spot['begriff']:<22}" + "".join(f"{m:>22}" for m in marks))
        if args.details:
            for variant, text in texts:
                print(f"      {variant}: {text}")
        rows.append([spot["video_id"], spot["zeit"], spot["begriff"], *marks])

    print(f"\n{'Richtig':<42}" + "".join(f"{f'{score[v]} / {len(spots)}':>22}" for v in args.variants))

    RESULT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with RESULT_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["video_id", "zeit", "begriff", *args.variants])
        writer.writerows(rows)
        writer.writerow(["", "", "Richtig", *[score[v] for v in args.variants]])
    print(f"Ergebnis gespeichert: {RESULT_FILE}")

    # Auffälligkeiten über alle Videos der Stichprobe
    video_ids = sorted({spot["video_id"] for spot in spots})
    print(f"\n{'Auffälligkeiten (alle ' + str(len(video_ids)) + ' Videos)':<42}" + "".join(f"{v:>22}" for v in args.variants))
    for label, measure in (("Wiederholungen", lambda segs: repeated_phrases(" ".join(s["text"] for s in segs))),
                           (f"Lücken > {GAP_S} s", count_gaps)):
        values = []
        for variant in args.variants:
            all_segments = [cache.get((v_id, variant)) or load_segments(v_id, variant) for v_id in video_ids]
            values.append("fehlt" if any(s is None for s in all_segments)
                          else str(sum(measure(s) for s in all_segments)))
        print(f"{label:<42}" + "".join(f"{v:>22}" for v in values))
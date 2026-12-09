"""Findet Stellen im Transkript, an denen vermutlich Text fehlt.

Verdächtig ist eine Pause, vor der der Satz nicht zu Ende ist,
z. B. "..., bedeutet, dass jedes" und danach 7 s ohne Text.
Pausen nach einem Satzende sind dagegen meist echte Sprechpausen.

Aufruf:
    python src/find_gaps.py ySidRjdu7tM Fwy8igvfOuo dCqkA1jC3UI Pf3yTz8OZ7U
    python src/find_gaps.py Pf3yTz8OZ7U --variant small --min-gap 2
"""
import argparse
import json
from pathlib import Path

TRANSCRIPT_DIR = Path("data/transcripts")
DEFAULT_VARIANT = "large-v3-turbo-hints"
MIN_GAP_S = 3.0
SENTENCE_END = (".", "!", "?", ":")
CONTEXT_WORDS = 6


def fmt(seconds: float) -> str:
    s = int(seconds)
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def load_segments(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return data["segments"] if isinstance(data, dict) else data


def is_cut(text: str) -> bool:
    """True, wenn der Text mitten im Satz endet."""
    return not text.strip().endswith(SENTENCE_END)


def find_gaps(segments: list[dict], min_gap: float) -> list[dict]:
    """Alle Pausen ab min_gap Sekunden, mit Angabe, ob der Satz davor abbricht."""
    gaps = []
    for prev, nxt in zip(segments, segments[1:]):
        gap = nxt["start"] - prev["end"]
        if gap >= min_gap:
            gaps.append({"prev": prev, "next": nxt, "gap": gap, "cut": is_cut(prev["text"])})
    return gaps


def tail(text: str) -> str:
    words = text.split()
    return ("… " if len(words) > CONTEXT_WORDS else "") + " ".join(words[-CONTEXT_WORDS:])


def head(text: str) -> str:
    words = text.split()
    return " ".join(words[:CONTEXT_WORDS]) + (" …" if len(words) > CONTEXT_WORDS else "")


def main():
    parser = argparse.ArgumentParser(description="Satzabbrüche mit Pause im Transkript finden")
    parser.add_argument("video_ids", nargs="+")
    parser.add_argument("--variant", default=DEFAULT_VARIANT, help=f"Transkript-Variante (Standard: {DEFAULT_VARIANT})")
    parser.add_argument("--min-gap", type=float, default=MIN_GAP_S, help=f"Mindestpause in Sekunden (Standard: {MIN_GAP_S})")
    args = parser.parse_args()

    total_gaps = total_cuts = 0
    for video_id in args.video_ids:
        path = TRANSCRIPT_DIR / f"{video_id}.{args.variant}.json"
        if not path.exists():
            print(f"\n{video_id}: {path} nicht gefunden")
            continue

        gaps = find_gaps(load_segments(path), args.min_gap)
        cuts = [g for g in gaps if g["cut"]]
        total_gaps += len(gaps)
        total_cuts += len(cuts)

        print(f"\n{video_id}  ({args.variant}): {len(gaps)} Pausen ab {args.min_gap:g} s, davon {len(cuts)} mit Satzabbruch")
        for g in gaps:
            mark = "ABBRUCH" if g["cut"] else "       "
            print(f"  {mark}  {fmt(g['prev']['end'])} +{g['gap']:4.1f} s  "
                  f"„{tail(g['prev']['text'])}“  →  „{head(g['next']['text'])}“")

    print(f"\nGesamt: {total_gaps} Pausen, davon {total_cuts} mit Satzabbruch")


if __name__ == "__main__":
    main()
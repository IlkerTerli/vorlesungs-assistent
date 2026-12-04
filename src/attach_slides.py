"""Schritt 2.4: Folien den Transkript-Abschnitten zuordnen und neu indexieren.

Jeder Abschnitt (ca. 60 s) bekommt die Folie, die in seinem Zeitraum am längsten
zu sehen war. Der Folientitel fließt mit in die Suche ein.

Beispiel:
    python src/attach_slides.py ySidRjdu7tM Fwy8igvfOuo dCqkA1jC3UI
"""
import argparse
import json
from pathlib import Path

from chunk import fmt
from index import index_chunks, load_model

CHUNK_DIR = Path("data/chunks")
SLIDE_DIR = Path("data/slides")


def attach_slides(chunks: list[dict], slides: list[dict]) -> list[dict]:
    """Ordnet jedem Abschnitt die Folie mit der größten zeitlichen Überschneidung zu."""
    for c in chunks:
        best, best_overlap, numbers = None, 0.0, []
        for s in slides:
            overlap = min(c["end"], s["end"]) - max(c["start"], s["start"])
            if overlap > 0:
                numbers.append(s["number"] if s["number"] is not None else s["slide_id"])
                if overlap > best_overlap:
                    best, best_overlap = s, overlap
        if best is not None:
            c["slide_number"] = best["number"] if best["number"] is not None else best["slide_id"]
            c["slide_title"] = best["title"]
            c["slide_text"] = best["text"]
            c["slide_image"] = best["image"]
            c["slides"] = ", ".join(str(n) for n in numbers)
    return chunks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Folien den Abschnitten zuordnen")
    parser.add_argument("video_ids", nargs="+", help="Video-IDs, z. B. dCqkA1jC3UI")
    args = parser.parse_args()

    model = load_model()
    for video_id in args.video_ids:
        chunk_path = CHUNK_DIR / f"{video_id}.chunks.json"
        slide_path = SLIDE_DIR / f"{video_id}.slides.json"
        chunks = json.loads(chunk_path.read_text(encoding="utf-8"))
        slides = json.loads(slide_path.read_text(encoding="utf-8"))

        chunks = attach_slides(chunks, slides)
        chunk_path.write_text(json.dumps(chunks, ensure_ascii=False, indent=2), encoding="utf-8")

        print(f"\n{video_id}: {len(chunks)} Abschnitte, {len(slides)} Folien")
        for c in chunks:
            print(f"  [{fmt(c['start'])} - {fmt(c['end'])}]  Folie {c.get('slide_number', '?'):>2}"
                  f"  {c.get('slide_title', '')[:55]}  (sichtbar: {c.get('slides', '-')})")
        total = index_chunks(chunks, model)
        print(f"  Neu indexiert. Abschnitte in der Datenbank: {total}")
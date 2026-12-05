"""Folien und Transkript zusammenführen.

make_slide_chunks: bildet die Abschnitte entlang der Folienwechsel, sodass jeder
Abschnitt genau zu einer Folie gehört (genaue Folienangabe in den Antworten).
attach_slides: ältere Variante für feste 60-Sekunden-Abschnitte; jeder Abschnitt
bekommt die Folie, die in seinem Zeitraum am längsten zu sehen war.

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


MAX_CHUNK_S = 75   # längere Folien werden in mehrere Abschnitte geteilt
MIN_CHUNK_S = 10   # sehr kurze Folien (z. B. Zwischenfolien) gehen in den nächsten Abschnitt ein


def slide_fields(slide: dict) -> dict:
    return {
        "slide_number": slide["number"] if slide.get("number") is not None else slide["slide_id"],
        "slide_title": slide.get("title", ""),
        "slide_text": slide.get("text", ""),
        "slide_image": slide.get("image", ""),
    }


def make_slide_chunks(segments: list[dict], slides: list[dict]) -> list[dict]:
    """Ein Abschnitt pro Folie; lange Folien werden in Stücke von höchstens MAX_CHUNK_S geteilt."""
    # 1) Transkript-Segmente der Folie zuordnen, in deren Zeitraum ihre Mitte liegt
    groups = []
    for i, slide in enumerate(slides):
        start = 0.0 if i == 0 else slide["start"]
        end = float("inf") if i == len(slides) - 1 else slide["end"]
        segs = [s for s in segments if start <= (s["start"] + s["end"]) / 2 < end]
        if segs:
            groups.append([slide, segs])

    # 2) Sehr kurze Folien (z. B. Zwischenfolien) mit der nächsten Folie zusammenlegen
    merged = []
    for i, (slide, segs) in enumerate(groups):
        if merged and merged[-1][2]:  # vorherige Folie war zu kurz: ihren Text voranstellen
            segs = merged.pop()[1] + segs
        too_short = segs[-1]["end"] - segs[0]["start"] < MIN_CHUNK_S
        merged.append([slide, segs, too_short and i < len(groups) - 1])

    # 3) Lange Folien in mehrere Abschnitte aufteilen
    parts = []
    for slide, segs, _ in merged:
        part = []
        for seg in segs:
            if part and seg["end"] - part[0]["start"] > MAX_CHUNK_S:
                parts.append((slide, part))
                part = []
            part.append(seg)
        parts.append((slide, part))

    chunks = []
    for i, (slide, part) in enumerate(parts):
        fields = slide_fields(slide)
        chunks.append({
            "chunk_id": i,
            "start": part[0]["start"],
            "end": part[-1]["end"],
            "text": " ".join(s["text"] for s in part),
            **fields,
            "slides": str(fields["slide_number"]),
        })
    return chunks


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
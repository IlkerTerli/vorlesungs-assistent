"""Schritt 2.2: Folienwechsel im Video erkennen und je Folie ein Bild speichern.

Beispiel:
    python src/slides.py data/video/ySidRjdu7tM.mp4
"""
import argparse
import json
import time
from pathlib import Path

import cv2
import numpy as np

SLIDE_DIR = Path("data/slides")


def fmt(seconds: float) -> str:
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def small_gray(frame: np.ndarray) -> np.ndarray:
    """Verkleinertes Graustufenbild: schneller zu vergleichen und unempfindlich gegen Bildrauschen."""
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return cv2.resize(gray, (320, 180), interpolation=cv2.INTER_AREA)


def change_ratio(a: np.ndarray, b: np.ndarray, pixel_threshold: int = 30) -> float:
    """Anteil der Pixel (0 bis 1), die sich zwischen zwei Bildern deutlich verändert haben."""
    diff = cv2.absdiff(a, b)
    return float(np.count_nonzero(diff > pixel_threshold)) / diff.size


def detect_slides(video_path: Path, sample_every: float = 1.0,
                  threshold: float = 0.005, min_duration: float = 2.0) -> list[dict]:
    """Nimmt jede Sekunde ein Bild und startet eine neue Folie, sobald es sich
    deutlich vom ersten Bild der aktuellen Folie unterscheidet."""
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise RuntimeError(f"OpenCV kann das Video nicht öffnen: {video_path}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    step = max(1, round(fps * sample_every))

    segments = []
    current = None
    idx = 0
    while cap.grab():
        if idx % step == 0:
            ok, frame = cap.retrieve()
            if ok:
                t = idx / fps
                small = small_gray(frame)
                if current is None:
                    current = {"start": t, "ref": small, "frame": frame}
                elif change_ratio(current["ref"], small) > threshold:
                    segments.append({"start": current["start"], "end": t, "frame": current["frame"]})
                    current = {"start": t, "ref": small, "frame": frame}
                else:
                    # Immer das letzte Bild merken: bei Folien, die sich Punkt für Punkt
                    # aufbauen, ist das die vollständige Folie
                    current["frame"] = frame
        idx += 1
    cap.release()
    if current is not None:
        segments.append({"start": current["start"], "end": idx / fps, "frame": current["frame"]})

    # Sehr kurze Abschnitte (z. B. Überblendungen zwischen zwei Folien) der nächsten Folie zuschlagen
    cleaned, pending_start = [], None
    for seg in segments:
        if seg["end"] - seg["start"] < min_duration:
            if pending_start is None:
                pending_start = seg["start"]
            continue
        if pending_start is not None:
            seg["start"] = pending_start
            pending_start = None
        cleaned.append(seg)
    if pending_start is not None and cleaned:
        cleaned[-1]["end"] = segments[-1]["end"]
    return cleaned


def save_slides(video_path: Path, slides: list[dict]) -> Path:
    """Speichert ein Bild pro Folie und eine JSON-Datei mit den Zeitspannen."""
    video_id = video_path.stem
    out_dir = SLIDE_DIR / video_id
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("slide_*.jpg"):
        old.unlink()

    records = []
    for i, s in enumerate(slides, start=1):
        image = out_dir / f"slide_{i:03d}.jpg"
        cv2.imwrite(str(image), s["frame"])
        records.append({
            "slide_id": i,
            "start": round(s["start"], 1),
            "end": round(s["end"], 1),
            "image": image.as_posix(),
        })

    out_json = SLIDE_DIR / f"{video_id}.slides.json"
    out_json.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    return out_json


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Folienwechsel im Video erkennen")
    parser.add_argument("videos", nargs="+", help="Pfad(e) zu Videos in data/video")
    parser.add_argument("--threshold", type=float, default=0.005,
                        help="Anteil veränderter Pixel, ab dem eine neue Folie beginnt")
    args = parser.parse_args()

    for video in args.videos:
        path = Path(video)
        print(f"\n{path.name}: suche Folienwechsel ...")
        start = time.time()
        slides = detect_slides(path, threshold=args.threshold)
        out_json = save_slides(path, slides)

        for i, s in enumerate(slides, start=1):
            print(f"  Folie {i:3d}  {fmt(s['start'])} - {fmt(s['end'])}  ({s['end'] - s['start']:.0f} s)")
        print(f"  {len(slides)} Folien erkannt in {time.time() - start:.0f} s")
        print(f"  Bilder: {SLIDE_DIR / path.stem}  |  Zeitspannen: {out_json}")
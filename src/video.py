"""Schritt 2.1: Video (nur Bild, ohne Ton) für die Folienerkennung herunterladen.

Beispiel:
    python src/video.py "https://www.youtube.com/watch?v=..." "weitere URL" ...
"""
import argparse
from pathlib import Path

import cv2
import yt_dlp

VIDEO_DIR = Path("data/video")

# Bevorzugt 720p mit H.264 (avc1), das kann OpenCV unter Windows sicher lesen.
# Die weiteren Varianten sind Ausweichlösungen, falls YouTube das nicht anbietet.
VIDEO_FORMAT = (
    "bestvideo[height<=720][vcodec^=avc1]"
    "/bestvideo[height<=720][ext=mp4]"
    "/best[height<=720][ext=mp4]"
    "/best[ext=mp4]"
)


def download_video(url: str) -> Path:
    """Lädt nur die Bildspur herunter (kein ffmpeg nötig). Vorhandene Dateien werden übersprungen."""
    VIDEO_DIR.mkdir(parents=True, exist_ok=True)
    opts = {
        "format": VIDEO_FORMAT,
        "outtmpl": str(VIDEO_DIR / "%(id)s.%(ext)s"),
        "noplaylist": True,
        "quiet": True,
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=True)
        path = Path(ydl.prepare_filename(info))
    print(f"Video: {path} | {info.get('height')}p | Codec: {info.get('vcodec')}")
    return path


def check_video(path: Path, at_seconds: float = 60) -> None:
    """Prüft, ob OpenCV das Video lesen kann, und speichert ein Testbild."""
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        print("  FEHLER: OpenCV kann dieses Video nicht öffnen.")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    duration = frames / fps if fps else 0

    cap.set(cv2.CAP_PROP_POS_MSEC, at_seconds * 1000)
    ok, frame = cap.read()
    cap.release()

    print(f"  OpenCV: {width}x{height}, {fps:.0f} fps, Dauer {duration / 60:.1f} min")
    if ok:
        out = path.with_name(f"{path.stem}_test.jpg")
        cv2.imwrite(str(out), frame)
        print(f"  Testbild bei {at_seconds:.0f} s gespeichert: {out}")
    else:
        print("  FEHLER: Konnte kein Bild aus dem Video lesen.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Videos für die Folienerkennung herunterladen")
    parser.add_argument("urls", nargs="+", help="Eine oder mehrere Video-URLs")
    args = parser.parse_args()

    for url in args.urls:
        video_path = download_video(url)
        check_video(video_path)
        print()
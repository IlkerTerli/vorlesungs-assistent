"""Komplette Pipeline: vom Video-Link bis zur durchsuchbaren Vorlesung.

Beispiele:
    python src/pipeline.py "https://www.youtube.com/watch?v=..."            # nur Ton
    python src/pipeline.py "https://www.youtube.com/watch?v=..." --folien   # mit Folienerkennung

Mit --folien werden zuerst die Folien erkannt und ihre Fachbegriffe dann
als Hinweise für die Transkription genutzt. Danach korrigiert der Folientext
typische Fehler im Transkript (correct.py).
Empfohlen: --model large-v3-turbo (genauer, aber langsamer als small).
"""
import argparse
import json
import time
from pathlib import Path

from chunk import fmt, make_chunks
from index import index_chunks
from ingest import RAW_DIR, download_audio, import_local
from transcribe import transcribe

TRANSCRIPT_DIR = Path("data/transcripts")
CHUNK_DIR = Path("data/chunks")
SLIDE_DIR = Path("data/slides")
VIDEO_SUFFIXES = {".mp4", ".mkv", ".webm", ".mov", ".avi"}


def step(title: str) -> None:
    print(f"\n{'=' * 60}\n{title}\n{'=' * 60}")


def process_slides(source: str, audio_path: Path, video_id: str) -> list[dict]:
    """Video holen, Folienwechsel erkennen und Folientext lesen.
    Bereits vorhandene Ergebnisse werden wiederverwendet."""
    # Erst hier importieren, damit die Pipeline ohne --folien auch ohne OpenCV/Tesseract läuft
    from ocr import ocr_slides
    from slides import detect_slides, save_slides
    from video import download_video

    slide_json = SLIDE_DIR / f"{video_id}.slides.json"
    if slide_json.exists():
        slides = json.loads(slide_json.read_text(encoding="utf-8"))
        if slides and "text" in slides[0]:
            print(f"Folien existieren schon, überspringe: {slide_json}")
            return slides

    if source.startswith(("http://", "https://")):
        video_path = download_video(source)
    elif audio_path.suffix.lower() in VIDEO_SUFFIXES:
        video_path = audio_path
    else:
        print("Lokale Audiodatei ohne Bild: Folienerkennung nicht möglich.")
        return []

    detected = detect_slides(video_path)
    save_slides(video_path, detected)
    print(f"{len(detected)} Folienwechsel erkannt, lese Folientext ...")
    slides = ocr_slides(slide_json)
    slide_json.write_text(json.dumps(slides, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(slides)} Folien nach dem Zusammenfassen")
    return slides


def run_transcription(audio_path: Path, video_id: str, model_size: str,
                      language: str, use_hints: bool) -> dict:
    """Transkribiert mit Folienhinweisen (falls Folien vorhanden) oder normal.
    Ein vorhandenes Transkript wird wiederverwendet."""
    variant = f"{model_size}-hints" if use_hints else model_size
    transcript_path = TRANSCRIPT_DIR / f"{video_id}.{variant}.json"
    if transcript_path.exists():
        print(f"Transkript existiert schon, überspringe: {transcript_path}")
        return json.loads(transcript_path.read_text(encoding="utf-8"))

    if use_hints:
        from transcribe_hints import load_whisper, transcribe_with_hints

        model = load_whisper(model_size)
        data = transcribe_with_hints(model, video_id, language)
        data["model"] = model_size
    else:
        data = transcribe(audio_path, model_size, language)

    TRANSCRIPT_DIR.mkdir(parents=True, exist_ok=True)
    transcript_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return data


def run(source: str, model_size: str = "small", language: str = "de",
        with_slides: bool = False, window: float = 60, overlap: float = 10) -> None:
    timings = {}
    total_steps = 5 if with_slides else 4
    n = 0

    # 1) Audio holen (yt-dlp überspringt den Download, wenn die Datei schon da ist)
    n += 1
    step(f"{n}/{total_steps}  Audio holen")
    t = time.time()
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    if source.startswith(("http://", "https://")):
        audio_path = download_audio(source)
    else:
        audio_path = import_local(source)
    video_id = audio_path.stem
    timings["Audio holen"] = time.time() - t
    print(f"Audio: {audio_path}")

    # 2) Optional: Folien erkennen und Folientext lesen (vor der Transkription,
    #    weil die Fachbegriffe der Folien als Hinweise für Whisper dienen)
    slides = []
    if with_slides:
        n += 1
        step(f"{n}/{total_steps}  Folien erkennen")
        t = time.time()
        slides = process_slides(source, audio_path, video_id)
        timings["Folien"] = time.time() - t

    # 3) Transkribieren
    n += 1
    step(f"{n}/{total_steps}  Transkribieren" + (" mit Folienhinweisen" if slides else ""))
    t = time.time()
    data = run_transcription(audio_path, video_id, model_size, language, use_hints=bool(slides))
    if slides:
        # Folien-gestützte Nachkorrektur (z. B. "SET 0" -> "SET NULL", "Idefix" -> "IDEF1X")
        from correct import correct_transcript

        data["segments"], changes = correct_transcript(data["segments"], slides)
        print(f"Nachkorrektur mit den Folien: {len(changes)} Segmente geändert")
    timings["Transkribieren"] = time.time() - t

    # 4) Abschnitte bilden und Folien zuordnen
    n += 1
    step(f"{n}/{total_steps}  Abschnitte bilden")
    t = time.time()
    meta_path = RAW_DIR / f"{video_id}.meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    if slides:
        # Abschnitte entlang der Folienwechsel: jeder Abschnitt gehört zu genau einer Folie
        from attach_slides import make_slide_chunks

        chunks = make_slide_chunks(data["segments"], slides)
    else:
        chunks = make_chunks(data["segments"], window, overlap)
    for c in chunks:
        c["video_id"] = video_id
        c["title"] = meta.get("title")
        c["url"] = meta.get("url")
    CHUNK_DIR.mkdir(parents=True, exist_ok=True)
    (CHUNK_DIR / f"{video_id}.chunks.json").write_text(
        json.dumps(chunks, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"{len(data['segments'])} Segmente -> {len(chunks)} Abschnitte")
    timings["Abschnitte bilden"] = time.time() - t

    # 5) In die Vektordatenbank schreiben (alte Einträge des Videos werden ersetzt)
    n += 1
    step(f"{n}/{total_steps}  In Vektordatenbank schreiben")
    t = time.time()
    total = index_chunks(chunks)
    timings["Indexieren"] = time.time() - t

    # Zusammenfassung
    step("Fertig")
    print(f"Video:      {meta.get('title') or video_id}")
    print(f"Audiolänge: {fmt(data['audio_duration_s'])}")
    if with_slides:
        print(f"Folien:     {len(slides)}" + ("  (Transkript mit Folienhinweisen)" if slides else ""))
    print()
    for name, sec in timings.items():
        print(f"  {name:<20} {sec:8.1f} s")
    print(f"  {'Gesamt':<20} {sum(timings.values()):8.1f} s\n")
    print(f"Abschnitte in der Datenbank (alle Videos): {total}")
    print('Jetzt fragen mit: python src/answer.py "Deine Frage"')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Vorlesung komplett verarbeiten")
    parser.add_argument("source", help="Video-URL oder Pfad zu einer lokalen Datei")
    parser.add_argument("--model", default="small", help="Whisper-Modell: tiny | base | small | medium | large-v3-turbo")
    parser.add_argument("--language", default="de")
    parser.add_argument("--folien", action="store_true",
                        help="Folien erkennen, per OCR auslesen und als Hinweise für die Transkription nutzen")
    args = parser.parse_args()
    run(args.source, args.model, args.language, with_slides=args.folien)
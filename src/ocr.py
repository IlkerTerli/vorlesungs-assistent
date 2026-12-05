"""Schritt 2.3: Folientext und Foliennummer per OCR (Tesseract) auslesen.

Abschnitte mit derselben Foliennummer (z. B. Folien, die Punkt für Punkt aufgebaut
werden) werden dabei zu einer Folie zusammengefasst. Zusätzlich werden Wörter
gemerkt, bei denen Tesseract unsicher war ("low_conf_words"): Sie werden später
nicht als Hinweis für Whisper verwendet, damit sich Lesefehler nicht fortpflanzen.

Beispiel:
    python src/ocr.py data/slides/dCqkA1jC3UI.slides.json
"""
import argparse
import json
import re
import shutil
import time
from pathlib import Path

import cv2
import pytesseract

# Standard-Installationsort unter Windows; sonst wird tesseract über den PATH gesucht
WINDOWS_TESSERACT = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
if WINDOWS_TESSERACT.exists():
    pytesseract.pytesseract.tesseract_cmd = str(WINDOWS_TESSERACT)
elif not shutil.which("tesseract"):
    raise SystemExit("Tesseract nicht gefunden. Bitte installieren (UB Mannheim, mit Sprache German).")

# Bildbereiche als Anteil von Breite/Höhe, abgestimmt auf das Folienlayout der TH Mannheim.
# Bei Vorlesungen mit anderem Layout müssen diese Werte angepasst werden.
NUMBER_BOX = (0.85, 0.92, 1.00, 1.00)   # Foliennummer unten rechts (x1, y1, x2, y2)
FOOTER_Y = 0.93                          # Fußzeile: alles darunter ignorieren
LOGO_BOX = (0.78, 0.00, 1.00, 0.17)      # Hochschul-Logo oben rechts ignorieren
LOGO_TEXT = re.compile(r"technische\s+hochschule|^mannheim$", re.IGNORECASE)
LOW_CONF = 85  # Wörter mit geringerer OCR-Sicherheit (0-100) gelten als unsicher
WORD = re.compile(r"[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß0-9\-]*")


def fmt(seconds: float) -> str:
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def crop(img, box):
    h, w = img.shape[:2]
    x1, y1, x2, y2 = box
    return img[int(y1 * h):int(y2 * h), int(x1 * w):int(x2 * w)]


def prepare(img, scale: float):
    """Graustufen, vergrößern und in Schwarz-Weiß umwandeln: so liest Tesseract am zuverlässigsten."""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    _, bw = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return bw


def read_number(img) -> int | None:
    """Liest die Foliennummer unten rechts (nur Ziffern)."""
    region = prepare(crop(img, NUMBER_BOX), scale=4)
    text = pytesseract.image_to_string(
        region, config="--psm 7 -c tessedit_char_whitelist=0123456789"
    )
    digits = re.sub(r"\D", "", text)
    return int(digits) if digits else None


def prepare_body(img):
    """Folie ohne Logo und Fußzeile, aufbereitet für die Texterkennung."""
    body = img.copy()
    h, w = body.shape[:2]
    body[int(FOOTER_Y * h):, :] = 255
    x1, y1, x2, y2 = LOGO_BOX
    body[int(y1 * h):int(y2 * h), int(x1 * w):int(x2 * w)] = 255
    return prepare(body, scale=2)


def read_text(body) -> str:
    """Liest den Folientext (Eingabe: Ergebnis von prepare_body)."""
    text = pytesseract.image_to_string(body, lang="deu")
    lines = [re.sub(r"^[•●▪·*+\-–]\s*", "", line).strip() for line in text.splitlines()]
    # Reste des Hochschul-Logos entfernen (steht auf der Titelfolie an anderer Stelle)
    lines = [line for line in lines if len(line) > 1 and not LOGO_TEXT.search(line)]
    return "\n".join(lines)


def low_conf_words(body) -> list[str]:
    """Wörter, bei denen Tesseract unsicher war (Sicherheit unter LOW_CONF)."""
    data = pytesseract.image_to_data(body, lang="deu", output_type=pytesseract.Output.DICT)
    unsure = set()
    for raw, conf in zip(data["text"], data["conf"]):
        conf = float(conf)
        if 0 <= conf < LOW_CONF:  # -1 bedeutet: kein Wort (z. B. Zeilen- oder Blockrahmen)
            for word in WORD.findall(raw):
                word = word.strip("-")
                if len(word) > 1:
                    unsure.add(word)
    return sorted(unsure)


def fill_missing_numbers(slides: list[dict]) -> None:
    """Ergänzt Foliennummern, die die OCR nicht lesen konnte, aus den Nachbarfolien.
    Beispiel: 4, ?, 6 wird zu 4, 5, 6. Die Titelfolie vor Folie 2 bekommt die 1."""
    if len(slides) > 1 and slides[0]["number"] is None and slides[1]["number"] == 2:
        slides[0]["number"] = 1
    for i in range(1, len(slides) - 1):
        prev_nr, next_nr = slides[i - 1]["number"], slides[i + 1]["number"]
        if slides[i]["number"] is None and prev_nr is not None and next_nr == prev_nr + 2:
            slides[i]["number"] = prev_nr + 1


def merge_by_number(slides: list[dict]) -> list[dict]:
    """Fasst aufeinanderfolgende Abschnitte mit derselben Foliennummer zusammen.
    Behalten wird das letzte Bild, weil es die vollständig aufgebaute Folie zeigt."""
    merged = []
    for s in slides:
        prev = merged[-1] if merged else None
        if prev and s["number"] is not None and s["number"] == prev["number"]:
            prev.update(end=s["end"], image=s["image"], title=s["title"], text=s["text"],
                        low_conf_words=s["low_conf_words"])
        else:
            merged.append(dict(s))
    for i, s in enumerate(merged, start=1):
        s["slide_id"] = i
    return merged


def ocr_slides(json_path: Path) -> list[dict]:
    slides = json.loads(json_path.read_text(encoding="utf-8"))
    for s in slides:
        img = cv2.imread(s["image"])
        s["number"] = read_number(img)
        body = prepare_body(img)
        s["text"] = read_text(body)
        s["low_conf_words"] = low_conf_words(body)
        s["title"] = s["text"].splitlines()[0] if s["text"] else ""
    fill_missing_numbers(slides)
    return merge_by_number(slides)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Folientext per OCR auslesen")
    parser.add_argument("slides_json", nargs="+", help="Pfad(e) zu data/slides/<video>.slides.json")
    args = parser.parse_args()

    for path_str in args.slides_json:
        path = Path(path_str)
        before = len(json.loads(path.read_text(encoding="utf-8")))
        print(f"\n{path.name}: lese {before} Folienbilder ...")
        start = time.time()
        slides = ocr_slides(path)
        path.write_text(json.dumps(slides, ensure_ascii=False, indent=2), encoding="utf-8")

        for s in slides:
            nr = f"Nr. {s['number']:>2}" if s["number"] is not None else "Nr.  ?"
            print(f"  {nr}  {fmt(s['start'])} - {fmt(s['end'])}  {s['title'][:70]}")
            if s["low_conf_words"]:
                print(f"           unsicher: {', '.join(s['low_conf_words'])[:100]}")
        print(f"  {before} Abschnitte -> {len(slides)} Folien in {time.time() - start:.0f} s")
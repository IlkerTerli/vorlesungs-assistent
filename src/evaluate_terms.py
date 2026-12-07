"""Phase 3/4: Wie gut erkennt Whisper die Fachbegriffe von den Folien?

Für jede Folie werden die Fachbegriffe aus dem Folientext gesammelt und geprüft,
ob sie im Transkript des Zeitraums vorkommen, in dem die Folie zu sehen war.
Ergebnis: Anteil der gefundenen Fachbegriffe ("Fachbegriff-Trefferquote").

Mit --selten werden nur echte Fachbegriffe gezählt: seltene Wörter und Abkürzungen,
ohne erkennbare OCR-Fehler (dieselbe Auswahl wie für die Whisper-Hinweise).

Beispiele:
    python src/evaluate_terms.py ySidRjdu7tM dCqkA1jC3UI
    python src/evaluate_terms.py ySidRjdu7tM --variants small small-hints
    python src/evaluate_terms.py ySidRjdu7tM --variants small small-hints --selten
"""
import argparse
import csv
import json
import re
from pathlib import Path

TRANSCRIPT_DIR = Path("data/transcripts")
SLIDE_DIR = Path("data/slides")
RESULT_FILE = Path("results/term_coverage.csv")
RESULT_FILE_RARE = Path("results/term_coverage_selten.csv")
MARGIN_S = 5  # Sekunden Puffer vor und nach jeder Folie

STOPWORDS = set("""
aber alle allem allen aller alles also ander andere anderem anderen anderer anderes
beispiel beispiele bereits besonders bestimmte dabei dadurch daher damit danach darin
darum davon dazu denen deren dessen diese diesem diesen dieser dieses durch eigene
einem einen einer eines einige einzelne etwa etwas gegen genau gibt haben hierbei
immer jedem jeden jeder jedes jedoch kann keine können meist mehrere muss müssen
nicht noch oder ohne sehr sein seine seinen seiner selbst sich sind sodass sollen
sowie über unter weitere welche welchem welchen welcher welches wenn werden wird
wobei wurde zwischen
""".split())

WORD = re.compile(r"[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß0-9\-]*")
ACRONYM = re.compile(r"[A-ZÄÖÜ]{2,}[A-Z0-9]*")


def normalize(text: str) -> str:
    """Kleinschreibung, Bindestriche und Satzzeichen vereinheitlichen."""
    return " " + re.sub(r"[^a-z0-9äöüß]+", " ", text.lower()) + " "


def extract_terms(slide_text: str) -> set[str]:
    """Fachbegriffe einer Folie: Abkürzungen (SQL, DBMS) und längere Wörter ohne Füllwörter."""
    terms = set()
    for word in WORD.findall(slide_text):
        word = word.strip("-")
        if ACRONYM.fullmatch(word) or (len(word) >= 6 and word.lower() not in STOPWORDS):
            terms.add(word)
    return terms


def repeated_phrases(text: str) -> int:
    """Zählt direkt wiederholte Wortgruppen aus 2 bis 6 Wörtern, z. B. "der Logmanager, der Logmanager".
    Das ist ein typisches Zeichen dafür, dass Whisper in eine Schleife geraten ist."""
    words = re.findall(r"\w+", text.lower())
    count = 0
    for n in range(2, 7):
        for i in range(len(words) - 2 * n + 1):
            if words[i:i + n] == words[i + n:i + 2 * n]:
                count += 1
    return count


def window_text(segments: list[dict], start: float, end: float) -> str:
    """Transkript-Text aus dem Zeitraum, in dem die Folie zu sehen war."""
    parts = [s["text"] for s in segments
             if s["end"] > start - MARGIN_S and s["start"] < end + MARGIN_S]
    return normalize(" ".join(parts))


def evaluate(video_id: str, variant: str, rare_only: bool = False) -> dict | None:
    transcript_path = TRANSCRIPT_DIR / f"{video_id}.{variant}.json"
    slide_path = SLIDE_DIR / f"{video_id}.slides.json"
    if not transcript_path.exists() or not slide_path.exists():
        return None

    data = json.loads(transcript_path.read_text(encoding="utf-8"))
    slides = json.loads(slide_path.read_text(encoding="utf-8"))

    if rare_only:
        # erst hier importieren: transcribe_hints importiert selbst dieses Modul
        from transcribe_hints import prepare_lecture, select_terms

        lecture = prepare_lecture(slides)

    checks = {}  # (Folie, Begriff) -> gefunden?
    for s in slides:
        text = window_text(data["segments"], s["start"], s["end"])
        terms = select_terms(s, lecture) if rare_only else extract_terms(s.get("text", ""))
        for term in terms:
            checks[(s["slide_id"], term)] = normalize(term) in text

    found = sum(checks.values())
    return {"video_id": video_id, "variant": variant, "title": data.get("source", video_id),
            "found": found, "total": len(checks), "checks": checks}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fachbegriff-Trefferquote messen")
    parser.add_argument("video_ids", nargs="+")
    parser.add_argument("--variants", nargs="+", default=["small"],
                        help="Transkript-Varianten, z. B. small small-hints")
    parser.add_argument("--selten", action="store_true",
                        help="nur seltene Fachbegriffe und Abkürzungen zählen (ohne OCR-Fehler)")
    args = parser.parse_args()

    rows = []
    for video_id in args.video_ids:
        results = [r for v in args.variants if (r := evaluate(video_id, v, args.selten))]
        if not results:
            print(f"\n{video_id}: keine Daten gefunden")
            continue
        print(f"\n{video_id}")
        for r in results:
            pct = 100 * r["found"] / max(r["total"], 1)
            print(f"  {r['variant']:<14} {r['found']:4d} / {r['total']:4d} Fachbegriffe gefunden  ({pct:5.1f} %)")
            rows.append([video_id, r["variant"], r["found"], r["total"], f"{pct:.1f}"])

        if len(results) == 2:
            base, new = results
            gained = sorted(t for k, t in base["checks"] if not base["checks"][(k, t)] and new["checks"].get((k, t)))
            lost = sorted(t for k, t in base["checks"] if base["checks"][(k, t)] and not new["checks"].get((k, t), True))
            print(f"  neu erkannt ({len(gained)}): {', '.join(sorted(set(gained))[:15])}")
            print(f"  verloren    ({len(lost)}): {', '.join(sorted(set(lost))[:15])}")
        else:
            missed = sorted({t for (k, t), ok in results[0]["checks"].items() if not ok})
            print(f"  Beispiele nicht gefunden: {', '.join(missed[:15])}")

    if rows:
        totals = {}
        for _, variant, found, total, _ in rows:
            f, t = totals.get(variant, (0, 0))
            totals[variant] = (f + found, t + total)
        print("\nGesamt")
        for variant, (f, t) in totals.items():
            print(f"  {variant:<14} {f:4d} / {t:4d}  ({100 * f / max(t, 1):5.1f} %)")

        result_file = RESULT_FILE_RARE if args.selten else RESULT_FILE
        result_file.parent.mkdir(parents=True, exist_ok=True)
        with result_file.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow(["video_id", "variante", "gefunden", "gesamt", "prozent"])
            writer.writerows(rows)
        print(f"\nErgebnis gespeichert: {result_file}")
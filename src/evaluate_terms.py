"""Phase 3/4: Wie gut erkennt Whisper die Fachbegriffe von den Folien?

Für jede Folie werden die Fachbegriffe aus dem Folientext gesammelt und geprüft,
ob sie im Transkript des Zeitraums vorkommen, in dem die Folie zu sehen war.
Ergebnis: Anteil der gefundenen Fachbegriffe ("Fachbegriff-Trefferquote").

Beispiele:
    python src/evaluate_terms.py ySidRjdu7tM dCqkA1jC3UI
    python src/evaluate_terms.py ySidRjdu7tM --variants small small-hints
"""
import argparse
import csv
import json
import re
from pathlib import Path

TRANSCRIPT_DIR = Path("data/transcripts")
SLIDE_DIR = Path("data/slides")
RESULT_FILE = Path("results/term_coverage.csv")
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


def window_text(segments: list[dict], start: float, end: float) -> str:
    """Transkript-Text aus dem Zeitraum, in dem die Folie zu sehen war."""
    parts = [s["text"] for s in segments
             if s["end"] > start - MARGIN_S and s["start"] < end + MARGIN_S]
    return normalize(" ".join(parts))


def evaluate(video_id: str, variant: str) -> dict | None:
    transcript_path = TRANSCRIPT_DIR / f"{video_id}.{variant}.json"
    slide_path = SLIDE_DIR / f"{video_id}.slides.json"
    if not transcript_path.exists() or not slide_path.exists():
        return None

    data = json.loads(transcript_path.read_text(encoding="utf-8"))
    slides = json.loads(slide_path.read_text(encoding="utf-8"))

    checks = {}  # (Folie, Begriff) -> gefunden?
    for s in slides:
        text = window_text(data["segments"], s["start"], s["end"])
        for term in extract_terms(s.get("text", "")):
            checks[(s["slide_id"], term)] = normalize(term) in text

    found = sum(checks.values())
    return {"video_id": video_id, "variant": variant, "title": data.get("source", video_id),
            "found": found, "total": len(checks), "checks": checks}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fachbegriff-Trefferquote messen")
    parser.add_argument("video_ids", nargs="+")
    parser.add_argument("--variants", nargs="+", default=["small"],
                        help="Transkript-Varianten, z. B. small small-hints")
    args = parser.parse_args()

    rows = []
    for video_id in args.video_ids:
        results = [r for v in args.variants if (r := evaluate(video_id, v))]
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

        RESULT_FILE.parent.mkdir(parents=True, exist_ok=True)
        with RESULT_FILE.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow(["video_id", "variante", "gefunden", "gesamt", "prozent"])
            writer.writerows(rows)
        print(f"\nErgebnis gespeichert: {RESULT_FILE}")
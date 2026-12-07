"""Phase 4: Findet die Suche die richtige Stelle? (ohne Claude, also ohne API-Kosten)

Zwei Formate für Testfragen werden unterstützt:
- eval/testfragen.csv:        frage;video_id;folie        (Folien mit "|" getrennt)
- eval/testfragen_extern.csv: frage;fundstellen;art       (z. B. "ySidRjdu7tM:2|Fwy8igvfOuo:4")
art ist "stoff" (steht in den Vorlesungen), "teilweise" (nur zum Teil) oder "fremd"
(steht nicht in den Vorlesungen). Im alten Format gilt eine Frage ohne Video als fremd.

Gemessen wird:
- Treffer@1/@3/@5: Einer der besten 1/3/5 Abschnitte ist eine der richtigen Fundstellen
  (Video und Folie). Claude bekommt standardmäßig 5 Abschnitte als Kontext.
- Ähnlichkeit (Bedeutungssuche) bei Fragen im Stoff und außerhalb, und die Schwelle,
  die beide Gruppen am besten trennt.
Mit --modus vektor wird nur die Bedeutungssuche gemessen (zum Vergleich mit hybrid).

Beispiele:
    python src/evaluate_search.py
    python src/evaluate_search.py --datei eval/testfragen_extern.csv --modus vektor
"""
import argparse
import csv
from pathlib import Path
from statistics import median

DEFAULT_FILE = Path("eval/testfragen.csv")
RANKS = (1, 3, 5)
GROUPS = ("stoff", "teilweise")


def load_questions(path: Path) -> list[dict]:
    """Liest Testfragen; Ergebnis je Frage: frage, art, expected = {(video_id, folie), ...}."""
    with path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    questions = []
    for r in rows:
        if "fundstellen" in r:  # neues Format
            expected = {tuple(item.split(":")) for item in r["fundstellen"].split("|") if item}
            art = r["art"]
        else:                   # altes Format
            expected = {(r["video_id"], s) for s in r["folie"].split("|")} if r["video_id"] else set()
            art = "stoff" if r["video_id"] else "fremd"
        questions.append({"frage": r["frage"], "art": art, "expected": expected})
    return questions


def result_path(question_file: Path, name: str) -> Path:
    """results/<name>.csv für die Standarddatei, sonst z. B. results/<name>_extern.csv."""
    suffix = "" if question_file == DEFAULT_FILE else "_" + question_file.stem.replace("testfragen_", "")
    return Path("results") / f"{name}{suffix}.csv"


def field(hit: dict, key: str):
    """Wert aus einem Suchtreffer, egal ob direkt oder unter "metadata" gespeichert."""
    if key in hit:
        return hit[key]
    return (hit.get("metadata") or {}).get(key)


def is_correct(hit: dict, expected: set[tuple]) -> bool:
    return (field(hit, "video_id"), str(field(hit, "slide_number"))) in expected


def best_threshold(inside: list[float], outside: list[float]) -> tuple[float, float]:
    """Schwelle, bei der am meisten Fragen richtig eingeordnet werden (im Stoff / außerhalb)."""
    best = (0.0, 0.0)
    for t in sorted(set(inside + outside)):
        correct = sum(s >= t for s in inside) + sum(s < t for s in outside)
        accuracy = correct / (len(inside) + len(outside))
        if accuracy > best[1]:
            best = (t, accuracy)
    return best


if __name__ == "__main__":
    from index import load_model
    from search import search

    parser = argparse.ArgumentParser(description="Trefferquote der Suche messen")
    parser.add_argument("--datei", type=Path, default=DEFAULT_FILE, help="CSV mit Testfragen")
    parser.add_argument("--modus", choices=["hybrid", "vektor"], default="hybrid")
    args = parser.parse_args()

    questions = load_questions(args.datei)
    model = load_model()
    rows, inside, outside = [], [], []
    stats = {g: {"n": 0, **{r: 0 for r in RANKS}} for g in GROUPS}
    print(f"Modus: {args.modus}\n")
    print(f"{'Art':<9} {'@1':>3} {'@3':>3} {'@5':>3} {'Score':>6}  {'bester Treffer':<18} Frage")
    for q in questions:
        hits = search(q["frage"], k=max(RANKS), model=model, mode=args.modus)
        score = max(float(field(h, "score")) for h in hits)
        found = f"{field(hits[0], 'video_id')} F{field(hits[0], 'slide_number')}"
        if q["art"] in GROUPS:
            ok = {r: any(is_correct(h, q["expected"]) for h in hits[:r]) for r in RANKS}
            s = stats[q["art"]]
            s["n"] += 1
            for r in RANKS:
                s[r] += ok[r]
            inside.append(score)
            marks = " ".join(f"{'ja' if ok[r] else '-':>3}" for r in RANKS)
        else:
            ok = {r: None for r in RANKS}
            outside.append(score)
            marks = " ".join(f"{'':>3}" for _ in RANKS)
        print(f"{q['art']:<9} {marks} {score:6.3f}  {found:<18} {q['frage'][:90]}")
        rows.append([q["frage"], q["art"], found, f"{score:.3f}",
                     *["" if ok[r] is None else int(ok[r]) for r in RANKS]])

    print()
    for group, s in stats.items():
        if s["n"]:
            print(f"{group:<9} ({s['n']:2}):  " + "   ".join(
                f"Treffer@{r} {s[r]:2} ({100 * s[r] / s['n']:3.0f} %)" for r in RANKS))
    print(f"Ähnlichkeit bester Treffer  im Stoff: min {min(inside):.3f} | Median {median(inside):.3f} | max {max(inside):.3f}")
    if outside:
        print(f"                       außerhalb:  min {min(outside):.3f} | Median {median(outside):.3f} | max {max(outside):.3f}")
        t, acc = best_threshold(inside, outside)
        print(f"Beste Schwelle: {t:.3f} (ordnet {100 * acc:.0f} % der Fragen richtig ein)")

    out = result_path(args.datei, f"suche_{args.modus}" if args.modus != "hybrid" else "suche")
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["frage", "art", "bester_treffer", "score", *[f"treffer@{r}" for r in RANKS]])
        writer.writerows(rows)
    print(f"Ergebnis gespeichert: {out}")
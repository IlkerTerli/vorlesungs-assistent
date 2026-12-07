"""Phase 4: Findet die Suche die richtige Stelle? (ohne Claude, also ohne API-Kosten)

Testfragen stehen in eval/testfragen.csv: Frage, erwartetes Video und erwartete Folie
(mehrere richtige Folien mit "|" getrennt). Fragen ohne Video liegen außerhalb des Stoffs.

Gemessen wird:
- Treffer@1: Der beste Abschnitt stammt aus dem richtigen Video und von der richtigen Folie.
- Treffer@3: Einer der drei besten Abschnitte passt (so viele bekommt Claude als Kontext).
- Ähnlichkeit des besten Treffers bei Fragen im Stoff und außerhalb, und die Schwelle,
  die beide Gruppen am besten trennt (Grundlage für "Dazu gibt es nichts in den Vorlesungen").

Beispiel:
    python src/evaluate_search.py
"""
import csv
from pathlib import Path
from statistics import median

from index import load_model
from search import search

QUESTION_FILE = Path("eval/testfragen.csv")
RESULT_FILE = Path("results/suche.csv")
K = 3


def field(hit: dict, key: str):
    """Wert aus einem Suchtreffer, egal ob direkt oder unter "metadata" gespeichert."""
    if key in hit:
        return hit[key]
    return (hit.get("metadata") or {}).get(key)


def is_correct(hit: dict, video_id: str, slides: set[str]) -> bool:
    return field(hit, "video_id") == video_id and str(field(hit, "slide_number")) in slides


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
    with QUESTION_FILE.open(encoding="utf-8") as f:
        questions = list(csv.DictReader(f, delimiter=";"))

    model = load_model()
    rows, hits1, hits3, inside, outside = [], 0, 0, [], []
    print(f"{'':3} {'@1':>3} {'@3':>3} {'Score':>6}  {'bester Treffer':<26} Frage")
    for q in questions:
        hits = search(q["frage"], k=K, model=model)
        top = hits[0]
        score = float(field(top, "score"))
        found = f"{field(top, 'video_id')} F{field(top, 'slide_number')}"
        if q["video_id"]:
            slides = set(q["folie"].split("|"))
            ok1 = is_correct(top, q["video_id"], slides)
            ok3 = any(is_correct(h, q["video_id"], slides) for h in hits)
            hits1, hits3 = hits1 + ok1, hits3 + ok3
            inside.append(score)
            print(f"{'':3} {'ja' if ok1 else '-':>3} {'ja' if ok3 else '-':>3} {score:6.3f}  {found:<26} {q['frage']}")
        else:
            ok1 = ok3 = None
            outside.append(score)
            print(f"{'aus':3} {'':>3} {'':>3} {score:6.3f}  {found:<26} {q['frage']}")
        rows.append([q["frage"], q["video_id"], q["folie"], found, f"{score:.3f}",
                     "" if ok1 is None else int(ok1), "" if ok3 is None else int(ok3)])

    n = len(inside)
    print(f"\nTreffer@1: {hits1} / {n} ({100 * hits1 / n:.0f} %)   Treffer@{K}: {hits3} / {n} ({100 * hits3 / n:.0f} %)")
    print(f"Ähnlichkeit bester Treffer  im Stoff: min {min(inside):.3f} | Median {median(inside):.3f} | max {max(inside):.3f}")
    if outside:
        print(f"                       außerhalb:  min {min(outside):.3f} | Median {median(outside):.3f} | max {max(outside):.3f}")
        t, acc = best_threshold(inside, outside)
        print(f"Beste Schwelle: {t:.3f} (ordnet {100 * acc:.0f} % der Fragen richtig ein)")

    RESULT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with RESULT_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["frage", "video_id", "folie", "bester_treffer", "score", "treffer@1", f"treffer@{K}"])
        writer.writerows(rows)
    print(f"Ergebnis gespeichert: {RESULT_FILE}")
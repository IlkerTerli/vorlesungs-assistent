"""Phase 4: Wie gut sind die Antworten von Claude? (kostet einige Cent API-Guthaben)

Für jede Testfrage wird answer() aufgerufen und geprüft (Formate siehe evaluate_search.py):
- stoff / teilweise: Wird geantwortet (nicht abgelehnt) und nennt die Antwort mindestens
  eine der richtigen Fundstellen [Vorlesung, ..., Folie N]?
- fremd: Wird mit "nichts gefunden" abgelehnt?
Zusätzlich wird gezählt, wie viele Antworten wegen des Token-Limits abgeschnitten wurden.
Alle Antworten landen zum Nachlesen in results/antworten*.md.

Beispiele:
    python src/evaluate_answers.py
    python src/evaluate_answers.py --datei eval/testfragen_extern.csv
    python src/evaluate_answers.py --datei eval/testfragen_extern.csv --denken
"""
import argparse
import csv
import re
import time
from pathlib import Path

from evaluate_search import DEFAULT_FILE, GROUPS, load_questions, result_path


def lecture_titles() -> dict[str, str]:
    """video_id -> Kurzname der Vorlesung, so wie er in den Fundstellen steht."""
    from answer import short_title
    from index import get_collection

    metas = get_collection().get(include=["metadatas"])["metadatas"]
    return {m["video_id"]: short_title(m) for m in metas}


def cites_expected(text: str, expected: set[tuple], titles: dict[str, str]) -> bool:
    """Nennt die Antwort eine Fundstelle [Vorlesung, ..., Folie N], die zu den erwarteten passt?"""
    for citation in re.findall(r"\[([^\]]+)\]", text):
        numbers = set(re.findall(r"Folie\s+(\d+)", citation))
        for video_id, slide in expected:
            if titles.get(video_id, video_id) in citation and slide in numbers:
                return True
    return False


if __name__ == "__main__":
    from answer import answer
    from index import load_model

    parser = argparse.ArgumentParser(description="Antwortqualität messen")
    parser.add_argument("--datei", type=Path, default=DEFAULT_FILE, help="CSV mit Testfragen")
    parser.add_argument("-k", type=int, default=5, help="Anzahl der Abschnitte als Kontext")
    parser.add_argument("--denken", action="store_true", help="Claude vor der Antwort denken lassen")
    args = parser.parse_args()

    questions = load_questions(args.datei)
    titles = lecture_titles()
    model = load_model()
    rows, report = [], [f"# Antworten auf die Testfragen ({args.datei.name})\n"]
    stats = {g: {"n": 0, "answered": 0, "cited": 0} for g in GROUPS}
    foreign = {"n": 0, "refused": 0}
    asked = tokens_in = tokens_out = truncated = 0
    seconds = []
    start = time.time()

    for i, q in enumerate(questions, start=1):
        result = answer(q["frage"], args.k, model=model, thinking=args.denken)
        asked += result["asked_claude"]
        truncated += result["stop_reason"] == "max_tokens"
        if result["asked_claude"]:
            seconds.append(result["seconds"])
        tokens_in += result["input_tokens"]
        tokens_out += result["output_tokens"]

        if q["art"] in GROUPS:
            ok = result["found"] and cites_expected(result["answer"], q["expected"], titles)
            s = stats[q["art"]]
            s["n"], s["answered"], s["cited"] = s["n"] + 1, s["answered"] + result["found"], s["cited"] + ok
            verdict = "Fundstelle richtig" if ok else ("ABGELEHNT" if not result["found"] else "Fundstelle fehlt/falsch")
        else:
            foreign["n"] += 1
            foreign["refused"] += not result["found"]
            verdict = "richtig abgelehnt" if not result["found"] else "NICHT abgelehnt"

        claude = "Claude" if result["asked_claude"] else "ohne Claude"
        if result["stop_reason"] == "max_tokens":
            verdict += " (abgeschnitten)"
        print(f"{i:2}. {q['art']:<9} {verdict:<24} {result['best_score']:.3f}  {claude:<11}  {q['frage'][:80]}")
        rows.append([q["frage"], q["art"], verdict, f"{result['best_score']:.3f}",
                     int(result["asked_claude"]), result["input_tokens"], result["output_tokens"]])
        report.append(f"## {i}. {q['frage']}\n\n*{q['art']} · {verdict} · Ähnlichkeit {result['best_score']:.3f}"
                      f" · {claude}*\n\n{result['answer']}\n")

    print()
    for group, s in stats.items():
        if s["n"]:
            print(f"{group:<9} ({s['n']:2}):  beantwortet {s['answered']:2}, mit richtiger Fundstelle {s['cited']:2}"
                  f" ({100 * s['cited'] / s['n']:3.0f} %), abgelehnt {s['n'] - s['answered']}")
    if foreign["n"]:
        print(f"fremd     ({foreign['n']:2}):  richtig abgelehnt {foreign['refused']} / {foreign['n']}")
    print(f"Kontext: {args.k} Abschnitte | Denken: {'an' if args.denken else 'aus'} | "
          f"Claude gefragt: {asked} von {len(questions)} | abgeschnitten: {truncated}")
    print(f"Tokens: {tokens_in} rein, {tokens_out} raus | Antwortzeit im Schnitt "
          f"{sum(seconds) / max(len(seconds), 1):.1f} s | Dauer gesamt: {time.time() - start:.0f} s")

    out_csv = result_path(args.datei, "antworten_denken" if args.denken else "antworten")
    out_md = out_csv.with_suffix(".md")
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["frage", "art", "ergebnis", "score", "claude_gefragt", "tokens_rein", "tokens_raus"])
        writer.writerows(rows)
    out_md.write_text("\n".join(report), encoding="utf-8")
    print(f"Ergebnis gespeichert: {out_csv} und {out_md}")
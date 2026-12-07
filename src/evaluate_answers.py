"""Phase 4: Wie gut sind die Antworten von Claude? (kostet einige Cent API-Guthaben)

Für jede Testfrage aus eval/testfragen.csv wird answer() aufgerufen und geprüft:
- Fragen im Stoff: Wird geantwortet (nicht abgelehnt) und nennt die Antwort
  mindestens einmal die richtige Vorlesung mit der richtigen Folie als Fundstelle?
- Fragen außerhalb: Wird mit "nichts gefunden" abgelehnt?
Alle Antworten landen zum Nachlesen in results/antworten.md.

Beispiel:
    python src/evaluate_answers.py
"""
import csv
import re
import time
from pathlib import Path

from answer import answer, short_title
from index import get_collection, load_model

QUESTION_FILE = Path("eval/testfragen.csv")
RESULT_FILE = Path("results/antworten.csv")
ANSWER_FILE = Path("results/antworten.md")
K = 3


def lecture_titles() -> dict[str, str]:
    """video_id -> Kurzname der Vorlesung, so wie er in den Fundstellen steht."""
    metas = get_collection().get(include=["metadatas"])["metadatas"]
    return {m["video_id"]: short_title(m) for m in metas}


def cites_slide(text: str, title: str, slides: set[str]) -> bool:
    """Nennt die Antwort eine Fundstelle [Vorlesung, ..., Folie N] mit einer richtigen Folie?"""
    for citation in re.findall(r"\[([^\]]+)\]", text):
        numbers = set(re.findall(r"Folie\s+(\d+)", citation))
        if title in citation and numbers & slides:
            return True
    return False


if __name__ == "__main__":
    with QUESTION_FILE.open(encoding="utf-8") as f:
        questions = list(csv.DictReader(f, delimiter=";"))

    titles = lecture_titles()
    model = load_model()
    rows, report = [], ["# Antworten auf die Testfragen\n"]
    answered = cited = refused_ok = refused_wrong = asked = tokens_in = tokens_out = 0
    start = time.time()

    for i, q in enumerate(questions, start=1):
        result = answer(q["frage"], K, model=model)
        asked += result["asked_claude"]
        tokens_in += result["input_tokens"]
        tokens_out += result["output_tokens"]

        if q["video_id"]:
            slides = set(q["folie"].split("|"))
            ok_cite = result["found"] and cites_slide(result["answer"], titles[q["video_id"]], slides)
            answered += result["found"]
            cited += ok_cite
            refused_wrong += not result["found"]
            verdict = "Fundstelle richtig" if ok_cite else ("ABGELEHNT" if not result["found"] else "Fundstelle fehlt/falsch")
        else:
            refused_ok += not result["found"]
            verdict = "richtig abgelehnt" if not result["found"] else "NICHT abgelehnt"

        claude = "Claude" if result["asked_claude"] else "ohne Claude"
        print(f"{i:2}. {verdict:<24} {result['best_score']:.3f}  {claude:<11}  {q['frage']}")
        rows.append([q["frage"], q["video_id"], q["folie"], verdict, f"{result['best_score']:.3f}",
                     int(result["asked_claude"]), result["input_tokens"], result["output_tokens"]])
        report.append(f"## {i}. {q['frage']}\n\n*{verdict} · Ähnlichkeit {result['best_score']:.3f} · {claude}*\n\n"
                      f"{result['answer']}\n")

    n_in = sum(1 for q in questions if q["video_id"])
    n_out = len(questions) - n_in
    print(f"\nFragen im Stoff ({n_in}):   beantwortet {answered}, davon mit richtiger Folie {cited}"
          f" ({100 * cited / n_in:.0f} %), fälschlich abgelehnt {refused_wrong}")
    print(f"Fragen außerhalb ({n_out}):  richtig abgelehnt {refused_ok} / {n_out}")
    print(f"Claude gefragt: {asked} von {len(questions)} | Tokens: {tokens_in} rein, {tokens_out} raus"
          f" | Dauer: {time.time() - start:.0f} s")

    RESULT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with RESULT_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["frage", "video_id", "folie", "ergebnis", "score", "claude_gefragt",
                         "tokens_rein", "tokens_raus"])
        writer.writerows(rows)
    ANSWER_FILE.write_text("\n".join(report), encoding="utf-8")
    print(f"Ergebnis gespeichert: {RESULT_FILE} und {ANSWER_FILE}")
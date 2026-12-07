"""Schritt 15: Fragen zur Vorlesung beantworten (RAG mit Claude).

Zweistufige Prüfung, ob eine Frage zum Stoff gehört:
1. Ist selbst der beste Abschnitt kaum ähnlich (unter MIN_SCORE), wird Claude gar nicht
   gefragt: Die Frage liegt sicher außerhalb der Vorlesungen (spart API-Kosten).
2. Sonst entscheidet Claude anhand der Abschnitte: Teilwissen wird beantwortet (mit Hinweis,
   was fehlt); nur wenn gar nichts passt, beginnt die Antwort mit dem festen Satz NOT_FOUND.
   Den Satz kann man automatisch erkennen (is_not_found).
Gesucht wird hybrid (Bedeutung + Stichwörter, siehe search.py), Kontext sind K Abschnitte.

Claude Haiku 5.5 "denkt" standardmäßig vor der Antwort (adaptive thinking). Diese Denk-Tokens
zählen zu max_tokens; bei knappem Limit bricht die Antwort sonst mitten im Satz ab. Für RAG
mit fertigem Kontext schalten wir das Denken standardmäßig aus (schneller, günstiger);
mit thinking=True bzw. --denken lässt es sich zum Vergleich einschalten.

Beispiel:
    python src/answer.py "Was ist eine Menge?"
"""
import argparse
import os
import re
import sys
import time

import anthropic
from dotenv import load_dotenv

from search import fmt, search, video_link

load_dotenv()  # liest ANTHROPIC_API_KEY aus der .env

MODEL = "claude-haiku-5-5"
MIN_SCORE = 0.80  # gemessen mit evaluate_search.py: Fragen im Stoff lagen alle über 0,81
K = 5  # Abschnitte als Kontext; mehrteilige Fragen brauchen mehr als 3
MAX_TOKENS = 4000  # Obergrenze für Denken + Antwort
NOT_FOUND = "Dazu habe ich in den Vorlesungen nichts gefunden."

SYSTEM_PROMPT = f"""Du bist ein Lernassistent für Studierende und beantwortest Fragen zu Vorlesungen.
Regeln:
- Antworte ausschließlich auf Basis der bereitgestellten Ausschnitte aus den Vorlesungen.
- Wenn die Ausschnitte die Frage nur teilweise beantworten, beantworte den Teil, der in den
  Ausschnitten steht (mit Fundstellen), und sage am Ende in einem Satz, welcher Teil der Frage
  in den Vorlesungen nicht behandelt wird. Beginne in diesem Fall NICHT mit dem Satz unten.
- Nur wenn die Ausschnitte gar nichts zur Frage enthalten, beginne deine Antwort genau mit
  dem Satz "{NOT_FOUND}" und erfinde nichts. Danach darfst du in einem Satz
  nennen, welche verwandten Themen in den Ausschnitten vorkommen.
- Gib bei jeder Aussage die Fundstelle in eckigen Klammern an. Übernimm sie genau so, wie sie
  über dem jeweiligen Ausschnitt steht (Vorlesung, Zeitraum, Folie), ohne den Namen der
  Vorlesung abzukürzen, z. B. [Normalisierung und Normalformen, 00:10:01 - 00:11:01, Folie 17].
- Das Transkript wurde automatisch erstellt und kann Erkennungsfehler enthalten.
  Wenn ein Folientext vorhanden ist, nutze ihn, um Fachbegriffe richtig zu schreiben.
  Korrigiere offensichtliche Fehler in deiner Antwort stillschweigend.
- Antworte auf Deutsch, klar verständlich und kurz (höchstens etwa 250 Wörter)."""

MAX_SLIDE_TEXT = 1500  # Folientext begrenzen, damit der Kontext nicht unnötig groß wird


def is_not_found(text: str) -> bool:
    """True, wenn die Antwort mit dem festen Satz für "nicht in den Vorlesungen" beginnt."""
    start = re.sub(r"[^a-zäöüß]", "", text[:150].lower())
    return re.sub(r"[^a-zäöüß]", "", NOT_FOUND.lower()) in start


def short_title(hit: dict) -> str:
    """Kurzname der Vorlesung, z. B. 'LinADI 1b' aus 'LinADI 1b - Lineare Algebra ...'."""
    title = hit.get("title") or hit.get("video_id", "Vorlesung")
    return title.split(" - ")[0]


def source_label(hit: dict) -> str:
    """Fundstelle als Text, z. B. 'Normalisierung und Normalformen, 00:10:01 - 00:11:01, Folie 17'."""
    label = f"{short_title(hit)}, {fmt(hit['start'])} - {fmt(hit['end'])}"
    if hit.get("slide_number") is not None:
        label += f", Folie {hit['slide_number']}"
    return label


def build_context(hits: list[dict]) -> str:
    """Formatiert die gefundenen Abschnitte mit Fundstelle, Folientext und Transkript."""
    parts = []
    for h in hits:
        part = f"[{source_label(h)}]\n"
        if h.get("slide_text"):
            part += f"Folientext:\n{h['slide_text'][:MAX_SLIDE_TEXT]}\n\nTranskript:\n"
        parts.append(part + h["text"])
    return "\n\n---\n\n".join(parts)


def answer(question: str, k: int = K, model=None, thinking: bool = False) -> dict:
    start = time.time()
    hits = search(question, k, model)  # hybride Suche (Bedeutung + Stichwörter)
    best_score = max((h["score"] for h in hits), default=0.0)  # Ähnlichkeit der Bedeutungssuche

    # Stufe 1: sicher außerhalb des Stoffs, Claude wird nicht gefragt
    if best_score < MIN_SCORE:
        return {
            "answer": NOT_FOUND,
            "hits": [],
            "found": False,
            "asked_claude": False,
            "best_score": best_score,
            "seconds": time.time() - start,
            "input_tokens": 0,
            "output_tokens": 0,
            "stop_reason": None,
        }

    # Stufe 2: Claude antwortet auf Basis der Abschnitte
    prompt = f"Ausschnitte aus den Vorlesungen:\n\n{build_context(hits)}\n\nFrage: {question}"
    client = anthropic.Anthropic()  # nutzt automatisch ANTHROPIC_API_KEY
    response = client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
        thinking={"type": "adaptive"} if thinking else {"type": "disabled"},
    )
    text = "".join(block.text for block in response.content if block.type == "text")
    found = not is_not_found(text)

    return {
        "answer": text,
        "hits": hits if found else [],  # ohne passende Antwort keine Quellen anzeigen
        "found": found,
        "asked_claude": True,
        "best_score": best_score,
        "seconds": time.time() - start,
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "stop_reason": response.stop_reason,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fragen zur Vorlesung beantworten")
    parser.add_argument("question", help="Deine Frage in Anführungszeichen")
    parser.add_argument("-k", type=int, default=K, help="Anzahl der Abschnitte als Kontext")
    parser.add_argument("--denken", action="store_true", help="Claude vor der Antwort denken lassen")
    args = parser.parse_args()

    if not os.getenv("ANTHROPIC_API_KEY"):
        sys.exit("Kein API-Schlüssel gefunden. Prüfe die Datei .env im Projektordner.")

    result = answer(args.question, args.k, thinking=args.denken)

    print("\n=== Antwort ===\n")
    print(result["answer"])
    if result["hits"]:
        print("\n=== Quellen ===")
        for h in result["hits"]:
            print(f"[{source_label(h)}]  {video_link(h)}")
    print(f"\nÄhnlichkeit bester Abschnitt: {result['best_score']:.3f}"
          f"{'' if result['asked_claude'] else f' (unter {MIN_SCORE}, Claude nicht gefragt)'}")
    print(f"Antwortzeit: {result['seconds']:.1f} s | "
          f"Tokens: {result['input_tokens']} rein, {result['output_tokens']} raus")

    if result["stop_reason"] == "max_tokens":
        print("Hinweis: Die Antwort wurde wegen des Token-Limits abgeschnitten.")
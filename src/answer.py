"""Schritt 15: Fragen zur Vorlesung beantworten (RAG mit Claude).

Beispiel:
    python src/answer.py "Was ist eine Menge?"
"""
import argparse
import os
import sys
import time

import anthropic
from dotenv import load_dotenv

from search import fmt, search, video_link

load_dotenv()  # liest ANTHROPIC_API_KEY aus der .env

MODEL = "claude-haiku-5-5"

SYSTEM_PROMPT = """Du bist ein Lernassistent für Studierende und beantwortest Fragen zu Vorlesungen.
Regeln:
- Antworte ausschließlich auf Basis der bereitgestellten Ausschnitte aus den Vorlesungen.
- Wenn die Ausschnitte die Frage nicht beantworten, sag das ehrlich, statt etwas zu erfinden.
- Gib bei jeder Aussage die Fundstelle in eckigen Klammern an: Vorlesung und Zeitstempel,
  und wenn eine Folie angegeben ist, auch die Folie, z. B. [LinADI 1a, 00:08:09] oder
  [Normalisierung und Normalformen, 00:10:01, Folie 17].
- Das Transkript wurde automatisch erstellt und kann Erkennungsfehler enthalten.
  Wenn ein Folientext vorhanden ist, nutze ihn, um Fachbegriffe richtig zu schreiben.
  Korrigiere offensichtliche Fehler in deiner Antwort stillschweigend.
- Antworte auf Deutsch, klar verständlich und kurz (höchstens etwa 200 Wörter)."""

MAX_SLIDE_TEXT = 1500  # Folientext begrenzen, damit der Kontext nicht unnötig groß wird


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


def answer(question: str, k: int = 3, model=None) -> dict:
    hits = search(question, k, model)
    prompt = f"Ausschnitte aus den Vorlesungen:\n\n{build_context(hits)}\n\nFrage: {question}"

    client = anthropic.Anthropic()  # nutzt automatisch ANTHROPIC_API_KEY
    start = time.time()
    response = client.messages.create(
        model=MODEL,
        max_tokens=1500,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
    )
    text = "".join(block.text for block in response.content if block.type == "text")

    return {
        "answer": text,
        "hits": hits,
        "seconds": time.time() - start,
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "stop_reason": response.stop_reason,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fragen zur Vorlesung beantworten")
    parser.add_argument("question", help="Deine Frage in Anführungszeichen")
    parser.add_argument("-k", type=int, default=3, help="Anzahl der Abschnitte als Kontext")
    args = parser.parse_args()

    if not os.getenv("ANTHROPIC_API_KEY"):
        sys.exit("Kein API-Schlüssel gefunden. Prüfe die Datei .env im Projektordner.")

    result = answer(args.question, args.k)

    print("\n=== Antwort ===\n")
    print(result["answer"])
    print("\n=== Quellen ===")
    for h in result["hits"]:
        print(f"[{source_label(h)}]  {video_link(h)}")
    print(f"\nAntwortzeit: {result['seconds']:.1f} s | "
          f"Tokens: {result['input_tokens']} rein, {result['output_tokens']} raus")

    if result["stop_reason"] == "max_tokens":
        print("Hinweis: Die Antwort wurde wegen des Token-Limits abgeschnitten.")
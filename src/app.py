"""Schritt 21: Weboberfläche für den Vorlesungs-Assistenten.

Fragen außerhalb der Vorlesungen werden ohne Quellen beantwortet (siehe answer.py).

Starten mit:
    streamlit run src/app.py
"""
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from answer import K, MIN_SCORE, answer, source_label
from index import get_collection, load_model
from search import video_link

load_dotenv()

st.set_page_config(page_title="Vorlesungs-Assistent", page_icon="🎓")


@st.cache_resource
def get_model():
    """Embedding-Modell nur einmal laden, nicht bei jeder Frage."""
    return load_model()


def list_lectures() -> list[str]:
    """Alle Vorlesungen, die in der Datenbank stecken."""
    metas = get_collection().get(include=["metadatas"])["metadatas"]
    return sorted({m.get("title") or m.get("video_id") for m in metas})


def make_stats(result: dict) -> str:
    """Kurze Infozeile unter der Antwort."""
    if not result["asked_claude"]:
        return (f"Keine passende Stelle gefunden (Ähnlichkeit {result['best_score']:.2f} "
                f"unter {MIN_SCORE:.2f}), Claude wurde nicht gefragt")
    return (f"Antwortzeit {result['seconds']:.1f} s · Ähnlichkeit {result['best_score']:.2f} · "
            f"Tokens: {result['input_tokens']} rein, {result['output_tokens']} raus")


def slide_caption(hit: dict) -> str:
    return f"Folie {hit['slide_number']}: {hit.get('slide_title', '')}"


def show_sources(hits: list[dict]) -> None:
    """Quellen mit Links. Zur besten Fundstelle werden Folie und Video nebeneinander gezeigt,
    zu den weiteren Fundstellen die Folie als kleines Vorschaubild."""
    if not hits:  # Frage außerhalb der Vorlesungen: keine Quellen
        return
    with st.expander(f"Quellen ({len(hits)})"):
        for i, h in enumerate(hits):
            st.markdown(f"**{source_label(h)}** · [Im Video öffnen]({video_link(h)})")
            image = h.get("slide_image")
            has_image = bool(image) and Path(image).exists()

            if i == 0 and h.get("url"):
                if has_image:
                    left, right = st.columns(2)
                    left.image(image, caption=slide_caption(h))
                    right.video(h["url"], start_time=int(h["start"]))
                else:
                    st.video(h["url"], start_time=int(h["start"]))
            elif has_image:
                st.image(image, width=320, caption=slide_caption(h))


# Seitenleiste
with st.sidebar:
    st.header("🎓 Vorlesungs-Assistent")
    st.caption("Fragen zu Vorlesungsvideos – mit Fundstellen direkt im Video.")
    k = st.slider("Abschnitte als Kontext", 1, 8, K)
    st.subheader("Vorlesungen in der Datenbank")
    for title in list_lectures():
        st.markdown(f"- {title}")
    if st.button("Verlauf löschen"):
        st.session_state.messages = []

if not os.getenv("ANTHROPIC_API_KEY"):
    st.error("Kein API-Schlüssel gefunden. Prüfe die Datei .env im Projektordner.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Bisheriger Verlauf
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant":
            show_sources(msg["hits"])
            st.caption(msg["stats"])

# Neue Frage
if question := st.chat_input("Stell eine Frage zur Vorlesung ..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Suche in den Vorlesungen ..."):
            result = answer(question, k, model=get_model())
        stats = make_stats(result)
        st.markdown(result["answer"])
        show_sources(result["hits"])
        st.caption(stats)

    st.session_state.messages.append(
        {"role": "assistant", "content": result["answer"], "hits": result["hits"], "stats": stats}
    )
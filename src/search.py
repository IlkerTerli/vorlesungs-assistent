"""Schritt 12: Die Vorlesungen mit einer Frage durchsuchen (hybride Suche).

Zwei Suchverfahren werden kombiniert:
- Bedeutungssuche (Vektor): Embedding der Frage gegen die Embeddings der Abschnitte.
  Findet auch umformulierte Fragen, ist aber bei langen Fragen manchmal ungenau.
- Stichwortsuche (BM25): zählt, welche Wörter der Frage in Transkript, Folientitel und
  Folientext vorkommen (seltene Wörter zählen mehr). Findet Fachbegriffe wie
  "Normalform" oder "Multiplizität" zuverlässig.
Beide Ranglisten werden mit Reciprocal Rank Fusion (RRF) zusammengeführt.
"score" bleibt die Kosinus-Ähnlichkeit der Bedeutungssuche (für die Mindest-Ähnlichkeit).

Beispiel:
    python src/search.py "Was ist eine Menge?"
    python src/search.py "Was ist eine Menge?" --modus vektor
"""
import argparse
import math
import re
from collections import Counter

from index import get_collection, load_model

RRF_K = 60  # Standardwert für Reciprocal Rank Fusion
BM25_K1, BM25_B = 1.5, 0.75
STOPWORDS = set("""
aber alle als also am an auch auf aus bei bin bis bzw da damit dann das dass dein dem den
denn der des die dies diese diesem diesen dieser dieses doch du durch ein eine einem einen
einer eines er es etwa für gibt hat hätte ich ihr im in ist ja jede jedem jeden jeder jedes
kann kannst man mein mir mit muss nach nicht noch nur ob oder ohne sich sie sind so soll
sollte über um und uns unter vom von vor wann war warum was weiß welche welchem welchen
welcher welches wenn wer werden wie wieso wir wird wo woher würde zu zum zur zwischen
eigentlich überhaupt einfach genau bitte erklären erkläre beispiel beispielsweise
""".split())
SUFFIXES = ("ungen", "ung", "en", "er", "es", "em", "e", "n", "s")


def fmt(seconds: float) -> str:
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def stem(word: str) -> str:
    """Sehr einfache Grundform: "Normalformen" -> "normalform", "Tabellen" -> "tabell"."""
    for suffix in SUFFIXES:
        if len(word) - len(suffix) >= 4 and word.endswith(suffix):
            return word[:-len(suffix)]
    return word


def tokenize(text: str) -> list[str]:
    return [stem(w) for w in re.findall(r"\w+", text.lower()) if len(w) > 1 and w not in STOPWORDS]


def bm25_scores(query: list[str], docs: list[list[str]]) -> list[float]:
    """BM25-Punktzahl jedes Dokuments für die Suchwörter."""
    n = len(docs)
    avg_len = sum(len(d) for d in docs) / max(n, 1)
    df = Counter(word for d in docs for word in set(d))
    scores = []
    for d in docs:
        tf = Counter(d)
        score = 0.0
        for word in set(query):
            if word in tf:
                idf = math.log((n - df[word] + 0.5) / (df[word] + 0.5) + 1)
                score += idf * tf[word] * (BM25_K1 + 1) / (
                    tf[word] + BM25_K1 * (1 - BM25_B + BM25_B * len(d) / avg_len))
        scores.append(score)
    return scores


_corpus = {"count": -1}


def corpus() -> dict:
    """Alle Abschnitte mit Stichwörtern; wird nur neu aufgebaut, wenn sich die Datenbank ändert."""
    collection = get_collection()
    if collection.count() != _corpus["count"]:
        data = collection.get(include=["documents", "metadatas"])
        tokens = []
        for doc, meta in zip(data["documents"], data["metadatas"]):
            # Folientitel doppelt: er fasst das Thema des Abschnitts am besten zusammen
            title = meta.get("slide_title", "")
            tokens.append(tokenize(f"{title} {title} {meta.get('slide_text', '')} {doc}"))
        _corpus.update(count=collection.count(), ids=data["ids"], tokens=tokens)
    return _corpus


def search(question: str, k: int = 3, model=None, mode: str = "hybrid") -> list[dict]:
    """Findet die k Abschnitte, die am besten zur Frage passen (mode: "hybrid" oder "vektor")."""
    model = model or load_model()
    collection = get_collection()
    n = collection.count()
    # Das e5-Modell erwartet den Vorsatz "query: " vor Suchanfragen
    query_emb = model.encode(["query: " + question], normalize_embeddings=True)
    res = collection.query(query_embeddings=query_emb.tolist(), n_results=n if mode == "hybrid" else k)
    hits = {id_: {"text": doc, "score": 1 - dist, **meta}
            for id_, doc, meta, dist in zip(res["ids"][0], res["documents"][0],
                                            res["metadatas"][0], res["distances"][0])}
    vector_rank = list(hits)  # schon nach Ähnlichkeit sortiert
    if mode != "hybrid":
        return [hits[i] for i in vector_rank[:k]]

    c = corpus()
    bm25 = dict(zip(c["ids"], bm25_scores(tokenize(question), c["tokens"])))
    bm25_rank = sorted(bm25, key=bm25.get, reverse=True)

    fused = Counter()
    for ranking in (vector_rank, bm25_rank):
        for rank, id_ in enumerate(ranking, start=1):
            fused[id_] += 1 / (RRF_K + rank)
    best = [id_ for id_, _ in fused.most_common() if id_ in hits][:k]
    return [{**hits[i], "bm25": round(bm25.get(i, 0.0), 2)} for i in best]


def video_link(hit: dict) -> str:
    """Link, der direkt an die Fundstelle im Video springt."""
    if not hit.get("url"):
        return ""
    sep = "&" if "?" in hit["url"] else "?"
    return f"{hit['url']}{sep}t={int(hit['start'])}s"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Vorlesungen durchsuchen")
    parser.add_argument("question", help="Deine Frage in Anführungszeichen")
    parser.add_argument("-k", type=int, default=3, help="Anzahl der Treffer")
    parser.add_argument("--modus", choices=["hybrid", "vektor"], default="hybrid")
    args = parser.parse_args()

    for rank, hit in enumerate(search(args.question, args.k, mode=args.modus), start=1):
        folie = f"  Folie {hit['slide_number']}" if hit.get("slide_number") is not None else ""
        print(f"\n#{rank}  [{fmt(hit['start'])} - {fmt(hit['end'])}]{folie}  Ähnlichkeit: {hit['score']:.2f}")
        print(f"    {video_link(hit)}")
        print(f"    {hit['text'][:250]}...")
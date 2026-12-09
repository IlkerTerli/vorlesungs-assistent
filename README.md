# Vorlesungs-Assistent

Fragen an Vorlesungsvideos – mit Antwort, Fundstelle im Video und passender Folie.

Projekt im Modul „KI in der Anwendung“, M.Sc. Wirtschaftsinformatik, Hochschule Worms.
Projektteam: Akif Güngör, Burak Kahraman, Ilker Terli

## Was das System kann

- Ein YouTube-Link genügt: Audio, Video und Folien werden automatisch verarbeitet.
- Folienwechsel werden erkannt, der Folientext per OCR gelesen.
- Die Fachbegriffe der Folien helfen Whisper beim Transkribieren und korrigieren danach typische Erkennungsfehler.
- Fragen werden mit Claude beantwortet, ausschließlich auf Basis der Vorlesungen und mit Fundstelle
  (Vorlesung, Zeitstempel, Folie). In der Weboberfläche erscheinen dazu das Folienbild und das Video an der passenden Stelle.
- Fragen außerhalb des Stoffs werden erkannt und abgelehnt statt mit erfundenen Fundstellen beantwortet.

## Funktionsweise

**1. Vorlesung einlesen** (einmal pro Video, `pipeline.py --folien`)

1. **Audio und Video** von YouTube laden (yt-dlp)
2. **Folien erkennen:** Folienwechsel über Pixelunterschiede (OpenCV), Foliennummer und -text per OCR (Tesseract).
   Unsicher gelesene Wörter werden markiert.
3. **Transkribieren** mit Whisper `large-v3-turbo`, Folie für Folie. Die seltenen Fachbegriffe der jeweiligen Folie
   gehen als Hinweis (`hotwords`) an Whisper. OCR-Lesefehler werden vorher herausgefiltert oder korrigiert
   (Worthäufigkeit mit `wordfreq`, Ähnlichkeit zu anderen Wörtern der Vorlesung).
   Eine **Qualitätskontrolle** prüft jede Folie auf Wiederholungsschleifen, fehlende Teile und Sätze, die mitten
   im Satz abbrechen und denen eine Pause folgt. Ist etwas auffällig, wird die Folie erneut transkribiert
   (ohne Hinweise, mit etwas Zufall bzw. ohne VAD-Filter) und das Ergebnis mit den wenigsten Problemen behalten.
4. **Nachkorrektur mit den Folien:** z. B. „SET 0“ → „SET NULL“, „Idefix“ → „IDEF1X“, doppelte Wörter an Segmentgrenzen.
5. **Abschnitte** entlang der Folienwechsel bilden (je Folie ein Abschnitt, lange Folien in Stücke von höchstens 75 s).
6. **Embeddings** (multilingual-e5-small) in die Vektordatenbank (ChromaDB) schreiben.

**2. Frage beantworten** (`app.py` bzw. `answer.py`)

1. **Hybride Suche:** Bedeutungssuche (Embeddings) und Stichwortsuche (BM25 über Transkript und Folientext),
   zusammengeführt mit Reciprocal Rank Fusion. Die 5 besten Abschnitte werden zum Kontext.
2. **Ähnlichkeit unter 0,80:** Die Frage liegt sicher außerhalb des Stoffs, Claude wird nicht gefragt.
3. **Claude Haiku 5.5** antwortet nur aus den Abschnitten, mit Fundstellen. Steht nur ein Teil der Antwort
   in den Vorlesungen, sagt Claude, was fehlt. Steht gar nichts drin, beginnt die Antwort mit
   „Dazu habe ich in den Vorlesungen nichts gefunden.“

Transkription, Folienerkennung, Embeddings und Datenbank laufen lokal. An die Claude-API werden nur die Frage
und die 5 gefundenen Abschnitte übertragen.

## Modelle und Verfahren

| Modell / Verfahren | Aufgabe | Art | Läuft |
|---|---|---|---|
| Whisper large-v3-turbo (faster-whisper) | Sprache → Text mit Wort-Zeitstempeln | Speech-to-Text | lokal |
| Tesseract 5 (Sprache Deutsch) | Folientext und Foliennummer lesen | OCR | lokal |
| OpenCV | Folienwechsel im Video erkennen | klassische Bildverarbeitung | lokal |
| intfloat/multilingual-e5-small | Text → Vektor für die Suche | Feature Extraction | lokal |
| BM25 (eigene Umsetzung) | Stichwortsuche | Information Retrieval | lokal |
| Claude Haiku 5.5 (Anthropic) | Antwort aus den Fundstellen formulieren | Text Generation | API |

Alle Modelle sind vortrainiert, es findet kein eigenes Training statt. Die Leistung entsteht durch die Kombination:
Folien als Hinweise und zur Korrektur, Qualitätskontrolle, hybride Suche und Regeln für die Antwort.

## Setup

Getestet mit Python 3.13 unter Windows.

```bash
python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
```

Die Paketversionen in `requirements.txt` sind festgelegt: Andere Versionen von faster-whisper bzw. ctranslate2
liefern leicht andere Transkripte und damit andere Messwerte. Nur yt-dlp hat eine Mindestversion,
weil ältere Versionen nach Änderungen bei YouTube nicht mehr funktionieren.

**Tesseract** ist kein Python-Paket und muss separat installiert werden (nur für `--folien`):
- Windows: Installer der UB Mannheim, dabei die Sprache „German“ auswählen
  (erwarteter Pfad: `C:\Program Files\Tesseract-OCR\tesseract.exe`)
- Linux: `sudo apt install tesseract-ocr tesseract-ocr-deu`
- macOS: `brew install tesseract tesseract-lang`

Für die Antworten wird ein API-Schlüssel von Anthropic benötigt. Dazu im Projektordner eine Datei `.env` anlegen:

```
ANTHROPIC_API_KEY=sk-ant-...
```

Die `.env` ist in der `.gitignore` eingetragen und wird nie committet.

## Nutzung

**Vorlesung einlesen** (empfohlen: mit Folien und großem Whisper-Modell):

```bash
python src/pipeline.py "https://www.youtube.com/watch?v=..." --folien --model large-v3-turbo
```

Ohne `--folien` läuft die einfache Variante (nur Ton, Whisper `small`, Abschnitte à 60 s).
Bereits erledigte Schritte (Download, Folien, Transkript) werden bei einem erneuten Lauf übersprungen.

**Fragen im Terminal:**

```bash
python src/answer.py "Was passiert bei ON DELETE SET NULL?"
```

**Weboberfläche:**

```bash
streamlit run src/app.py
```

Danach im Browser `http://localhost:8501` öffnen.

**Evaluation** (siehe Abschnitt „Ergebnisse“):

```bash
python src/check_spots.py --variants small small-hints large-v3-turbo-hints-korr      # Transkription: Stichprobe
python src/find_gaps.py ySidRjdu7tM Fwy8igvfOuo dCqkA1jC3UI Pf3yTz8OZ7U               # Transkription: Satzabbrüche
python src/evaluate_search.py --datei eval/testfragen_extern.csv                      # Suche (ohne API)
python src/evaluate_answers.py --datei eval/testfragen_extern.csv                     # Antworten (mit API)
```

## Projektstruktur

```
src/
  pipeline.py          Alle Schritte vom Link bis zur Datenbank in einem Befehl
  ingest.py            Audio holen (URL oder lokale Datei) + Metadaten
  video.py             Video holen (für die Folienerkennung)
  slides.py            Folienwechsel erkennen (OpenCV)
  ocr.py               Folientext, Foliennummer und unsichere Wörter (Tesseract)
  transcribe.py        Whisper-Transkription ohne Folien
  transcribe_hints.py  Whisper je Folie mit Fachbegriff-Hinweisen und Qualitätskontrolle
  correct.py           Folien-gestützte Nachkorrektur des Transkripts
  chunk.py             Abschnitte à 60 s (Variante ohne Folien)
  attach_slides.py     Abschnitte entlang der Folienwechsel
  index.py             Embeddings berechnen und in ChromaDB speichern
  search.py            Hybride Suche (Embeddings + BM25)
  answer.py            Antwort mit Claude (RAG), Erkennung von Fragen außerhalb des Stoffs
  app.py               Weboberfläche mit Streamlit
  evaluate_terms.py    Messung: Fachbegriff-Trefferquote der Transkripte
  check_spots.py       Messung: Stichprobe schwieriger Stellen, Wiederholungen, Lücken
  find_gaps.py         Messung: Sätze, die abbrechen und denen eine Pause folgt (fehlender Text)
  evaluate_search.py   Messung: Trefferquote der Suche
  evaluate_answers.py  Messung: Fundstellen und Ablehnungen in Claudes Antworten
eval/
  stichproben.csv      18 schwierige Stellen für die Transkription
  testfragen.csv       30 eigene Testfragen + 6 Fragen außerhalb des Stoffs
  testfragen_extern.csv  38 Testfragen aus dem Team (stoff / teilweise / fremd)
results/               Messergebnisse (CSV) und alle Antworten zum Nachlesen (MD)
.streamlit/config.toml Streamlit-Konfiguration
data/                  (nicht im Repo) Audio, Video, Folien, Transkripte, Abschnitte, Datenbank
```

## Ergebnisse

Testdaten: vier öffentliche Datenbank-Vorlesungen mit Folien (zusammen 63,5 Minuten), Laptop ohne GPU.

### Transkription

Stichprobe an 18 Stellen mit schwierigen Fachbegriffen (z. B. „SET NULL“, „IDEF1X“, „atomar“, „Matrikelnummer“):

| Variante | richtig | Wiederholungsschleifen | Satzabbrüche mit Pause |
|---|---|---|---|
| Whisper small | 5 / 18 | 1 | – |
| Whisper small + Folien-Hinweise | 5 / 18 | 1 | – |
| large-v3-turbo + Hinweise | 13 / 18 | 30 | – |
| + Qualitätskontrolle je Folie | 15 / 18 | 1 | – |
| + Nachkorrektur mit den Folien | 18 / 18 | 1 | 2 |
| + Prüfung auf Satzabbrüche | **17 / 18** | 1 | **0** |

Die Stellen wurden aus beobachteten Fehlern ausgewählt, und die Nachkorrektur wurde danach entwickelt.
Die Werte ab der Nachkorrektur sind daher optimistisch. Die Regeln nutzen aber nur den Folientext und keine Wortlisten.

Die Prüfung auf Satzabbrüche hat zwei echte Lücken geschlossen (7 s bzw. 3 s fehlender Text). Im dafür nötigen
neuen Lauf hat Whisper an einer anderen Stelle „SET NULL, NO ACTION“ als „SET, NO, NO ACTION“ erkannt;
diese Stelle der Stichprobe ging dadurch verloren. Eine Sonderregel nur für diese Stelle haben wir bewusst
nicht ergänzt, weil sie die Stichprobe wertlos machen würde.

Rechenzeit relativ zur Videolänge: `small` ca. 0,4–0,5, `large-v3-turbo` ca. 1,1–1,6 (CPU, 8 Threads;
der höhere Wert bei Folien, die erneut transkribiert werden).

### Suche (ohne API)

| Testfragen | Verfahren | Treffer@1 | Treffer@3 | Treffer@5 |
|---|---|---|---|---|
| eigene (30) | nur Embeddings | 93 % | 100 % | 100 % |
| eigene (30) | hybrid | 93 % | 100 % | 100 % |
| Team, im Stoff (27) | nur Embeddings | 59 % | 74 % | 81 % |
| Team, im Stoff (27) | **hybrid** | **81 %** | **96 %** | **100 %** |

### Antworten mit Claude

| Testfragen | Version | richtige Fundstelle (im Stoff) | Teilfragen beantwortet | Fragen außerhalb abgelehnt |
|---|---|---|---|---|
| eigene | Endstand | 30 / 30 | – | 6 / 6 |
| Team | erste Version (3 Abschnitte, strenge Ablehnung) | 16 / 27 (59 %) | 1 / 9 | 2 / 2 |
| Team | **Endstand** (hybrid, 5 Abschnitte, Teilantworten) | **27 / 27 (100 %)** | 7 / 9 | 2 / 2 |

Claude Haiku 5.5 „denkt“ standardmäßig vor der Antwort. Für RAG brachte das keinen Vorteil bei Fragen im Stoff
(27/27 mit und ohne Denken), verdoppelte aber die Antwortzeit (5,9 s statt 2,8 s) und die Ausgabe-Tokens.
Das Denken ist deshalb ausgeschaltet.

Antwortzeit pro Frage: ca. 2–3 s; Eingabe pro Frage: ca. 3.600 Tokens.

## Grenzen

- Die Bildbereiche für Foliennummer, Logo und Fußzeile in `ocr.py` sind auf das Folienlayout der getesteten
  Vorlesungen abgestimmt und müssen für andere Layouts angepasst werden.
- `large-v3-turbo` braucht auf der CPU etwa so lange wie das Video selbst; mit GPU deutlich weniger.
- Zwei Whisper-Läufe liefern nicht immer exakt dasselbe Transkript. Bei gleichem Audio, gleichem Code und
  gleichen Paketversionen waren die Ergebnisse in unseren Tests gleich, deshalb sind die Versionen festgelegt.
- Bricht ein Satz direkt am Folienwechsel ab, ohne dass eine Pause folgt, erkennt die Qualitätskontrolle
  das nicht (Beispiel: UML-Vorlesung, Folie 12, ca. 2 s fehlen).
- Die Testfragen aus dem Team wurden auch zur Fehleranalyse genutzt; die Werte nach der Verbesserung sind
  daher nicht mehr völlig unabhängig.
- Einzelne Erkennungsfehler bleiben (z. B. „Tschenn-Notation“ statt „Chen-Notation“).

## Ausblick

- Fachfremde Frageformulierungen vor der Suche von Claude in Fachbegriffe übersetzen lassen
- Reranking der Suchtreffer mit einem Cross-Encoder
- Auswahl einzelner Kurse in der Weboberfläche
- Word Error Rate gegen ein manuell erstelltes Referenztranskript
- Rückmeldung von Studierenden und Lehrenden im echten Einsatz

## Hinweise

- yt-dlp gibt ohne JavaScript-Laufzeit die Warnung „No supported JavaScript runtime“ aus. Der Download
  funktionierte in unseren Tests trotzdem. Sollte er künftig scheitern, hilft die Installation von
  [deno](https://deno.com) (siehe yt-dlp-Wiki, Abschnitt „EJS“).
- Die verwendeten Vorlesungsvideos sind öffentlich zugänglich und dienen nur als Testdaten für dieses Studienprojekt.
  Videos, Audio, Folienbilder, Transkripte und Datenbank liegen ausschließlich lokal im Ordner `data/` und sind
  nicht Teil des Repositorys.
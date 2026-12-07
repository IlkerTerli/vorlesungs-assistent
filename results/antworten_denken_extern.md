# Antworten auf die Testfragen (testfragen_extern.csv)

## 1. Was ist eigentlich der Unterschied zwischen einer Datenbank, einem Datenbankmanagementsystem und einem Datenbanksystem?

*stoff · Fundstelle richtig · Ähnlichkeit 0.919 · Claude*

Ein **Datenbanksystem (DBS)** ist das Gesamtsystem zur elektronischen Datenverwaltung. Es besteht aus zwei Teilen: dem **Datenbankmanagementsystem (DBMS)** und der **Datenbank (DB)** [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].

- **Datenbank (DB):** Die Menge der zu verwaltenden Daten selbst, im engeren Sinn auch „Datenbasis“ genannt [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].
- **Datenbankmanagementsystem (DBMS):** Die Verwaltungssoftware. Sie organisiert die strukturierte Speicherung, kontrolliert alle lesenden und schreibenden Zugriffe und legt das Datenbankmodell fest. Außerdem bestimmt sie maßgeblich Funktionalität und Geschwindigkeit des Systems. DBMS sind hochkomplexe Softwaresysteme [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Datenbanksystem (DBS):** Das Zusammenspiel aus beidem. Seine Aufgabe ist es, große Datenmengen effizient, konsistent und dauerhaft zu speichern und benötigte Teilmengen bedarfsgerecht für Benutzer und Anwendungsprogramme bereitzustellen [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].

Kurz gesagt: Die Datenbank sind die Daten, das DBMS ist die Software, die sie verwaltet, und das Datenbanksystem ist das Ganze aus Software und Daten. Das DBMS steht als Vermittler zwischen der Datenbasis und den Programmen oder Benutzenden [Grundlegende Definitionen, 00:01:15 - 00:01:39, Folie 3].

Ist das DBMS auf Tabellen basiert, spricht man von einem relationalen Datenbankmanagementsystem (RDBMS). Das relationale Datenbanksystem ist die gebräuchlichste Form [Grundlegende Definitionen, 00:01:40 - 00:02:15, Folie 4].

## 2. Warum sollte ich eine relationale Datenbank verwenden, wenn ich meine Daten auch einfach in einer Excel-Tabelle speichern kann?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.881 · Claude*

Die Ausschnitte beantworten Ihre Frage nur teilweise, da sie Excel nicht erwähnen. Zu den Eigenschaften relationaler Datenbanken steht aber Folgendes in den Vorlesungen:

- **Verknüpfte Tabellen:** Daten liegen in Tabellen (Relationen). Beziehungen zwischen Tabellen entstehen über Primär- und Fremdschlüssel, und die Kardinalität (1:1, 1:n, n:m) beschreibt, wie viele Datensätze miteinander verbunden sind [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7].
- **Kontrollierte Zugriffe:** Das Datenbankmanagementsystem (DBMS) kontrolliert alle lesenden und schreibenden Zugriffe und sorgt dafür, dass nur zulässige Operationen ausgeführt werden [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Vermeidung von Redundanz:** Durch Normalisierung werden vermeidbare Redundanzen beseitigt. Doppelt gespeicherte Daten können bei Änderungen inkonsistent werden, was zu Datenbank-Anomalien führt. Außerdem belegt mehrfache Speicherung unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].
- **Abfragen:** Mit der Relationenalgebra (Projektion, Selektion, Kreuzprodukt, Vereinigung, Differenz, Umbenennung) lassen sich Tabellen verknüpfen, filtern und auswerten [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].
- **Übersichtlichkeit und Leistung:** Die Tabellenstruktur macht relationale Systeme besonders übersichtlich und leistungsfähig [Grundlegende Definitionen, 00:01:40 - 00:02:15, Folie 4].

Ein direkter Vergleich zwischen relationalen Datenbanken und Excel-Tabellen wird in den Vorlesungen nicht behandelt.

## 3. Was bedeutet es, wenn Daten persistent und konsistent gespeichert werden?

*stoff · Fundstelle richtig · Ähnlichkeit 0.847 · Claude*

**Konsistent** bedeutet, dass die Daten widerspruchsfrei gespeichert werden. Redundante Daten können bei Änderungen inkonsistent werden, was zu Datenbank-Anomalien führt: veraltete oder widersprüchliche Informationen [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2]. Die Normalisierung soll deshalb Redundanzen vermeiden [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2]. Auch der Transaktionsmanager trägt dazu bei: Wenn nur ein Teil zusammenhängender Befehle erfolgreich ist, wird alles rückgängig gemacht [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6]. Der Lock-Manager verhindert, dass mehrere Nutzer gleichzeitig dieselben Daten ändern [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

**Persistent** bedeutet, dass die Daten dauerhaft verfügbar bleiben [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2]. Sie werden auf einem dauerhaften Speichermedium abgelegt, z. B. einer Festplatte [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6]. Der Recovery-Manager sorgt dafür, dass das System nach einem Fehler, etwa einem Stromausfall, wieder in einen korrekten Zustand zurückkehren kann [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

Die Vorlesungsausschnitte erklären, was diese Eigenschaften bedeuten, aber nicht im Detail, wie die Mechanismen technisch umgesetzt werden.

## 4. Was ist der Unterschied zwischen einer Entität, einem Entitätstyp und einem Attribut? Kannst du mir das anhand einer Studentendatenbank erklären?

*stoff · Fundstelle richtig · Ähnlichkeit 0.898 · Claude*

**Entitätstyp, Entität und Attribut** sind drei verschiedene Ebenen einer Datenbank:

- **Entitätstyp (Entitätsklasse):** Er entspricht einer Tabelle und beschreibt eine Klasse von individuell identifizierbaren Objekten [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4]. In der Studentendatenbank ist das die Tabelle **Student**, also die Klasse aller Studierenden.

- **Entität (Tupel, Datensatz):** Eine Entität ist ein einzelnes, konkretes Objekt dieser Klasse und entspricht einer Tabellenzeile [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4]. Im Beispiel ist **Fichte (MatrNr 26120)** eine Entität. Eine Zeile ist ein horizontaler Datensatz [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7].

- **Attribut (Spalte):** Ein Attribut ist eine Eigenschaft, die zu einer Entität gehört, und entspricht einer Tabellenspalte [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7]. In der Studentendatenbank sind **MatrNr** und **Name** Attribute.

**Zusammengefasst:**

| Begriff | Studentendatenbank | Tabellenebene |
|---|---|---|
| Entitätstyp | Student | gesamte Tabelle |
| Entität | Fichte, 26120 | eine Zeile |
| Attribut | MatrNr, Name | eine Spalte |

Der Entitätstyp ist also der Bauplan, die Entität ein konkreter Eintrag und das Attribut eine Eigenschaft, die jeder Eintrag besitzt. Die Matrikelnummer ist dabei der Primärschlüssel, der jeden Studierenden eindeutig identifiziert [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19].

## 5. Wie unterscheiden sich das konzeptuelle, das logische und das physische Datenbankschema voneinander?

*stoff · Fundstelle richtig · Ähnlichkeit 0.886 · Claude*

Die drei Schemata unterscheiden sich in ihrem Detaillierungsgrad und in ihrer Abhängigkeit vom Zielsystem:

- **Konzeptuelles Schema:** Es bildet den fachlichen Entwurf ab. Relevante Objekte, ihre Eigenschaften und Beziehungen werden in Text und Diagrammen erhoben. Es wird auch als semantisches Datenmodell (SDM) bezeichnet und entspricht dem fachlichen Modell der objektorientierten Analyse [Grundlegende Definitionen, 00:09:50 - 00:10:27, Folie 11].

- **Logisches Schema:** Das konzeptuelle Schema wird auf eine konkrete Datenbankstruktur abgebildet, meist das relationale Modell. Es wird um datentechnische Angaben wie Feldformate ergänzt und folgt den Regeln des gewählten DBMS. Es entspricht dem technischen Modell der Designphase [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12].

- **Physisches Schema:** Das logische Modell wird mit einem bestimmten DBMS umgesetzt. Dazu werden alle Angaben in der Syntax dieses Systems formuliert, etwa in SQL. Das Ergebnis ist die Grundlage, mit der die Datenbank technisch erzeugt und befüllt werden kann. Es entspricht der Implementierungsphase [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12].

Zusammengefasst wird aus dem fachlichen Modell zunächst ein technisches Modell und daraus schließlich ein systemspezifisches Schema. Auf Folie 14 werden diese Stufen zusätzlich mit Aktivitäten wie Typisierung, Schlüsseln, Integritätsregeln sowie Zugriffsoptimierung (z. B. Indexe) und CREATE-Kommandos verknüpft [Grundlegende Definitionen, 00:12:15 - 00:13:17, Folie 14]. Die Folientexte sind hier teilweise fehlerhaft erkannt, daher stützt sich diese Zuordnung vor allem auf das Transkript.

## 6. Warum haben Datenmodelle meistens eine längere Lebensdauer als die Software, die darauf zugreift?

*stoff · Fundstelle richtig · Ähnlichkeit 0.897 · Claude*

Datenmodelle haben in der Regel eine wesentlich längere Lebensdauer als Funktionen, Prozesse und damit auch die Software. Der Grundgedanke lautet: „Daten sind stabil, Funktionen sind es nicht.“ Daten werden auch dann weiter genutzt, wenn die Software, mit der sie verarbeitet wurden, ersetzt wird [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10].

Daraus folgt, dass Daten grundsätzlich allen Anwendungen zur Verfügung stehen sollten, die sie benötigen, und nicht nur einer bestimmten IT-Anwendung gehören sollten [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10].

## 7. Was ist der Unterschied zwischen Selektion und Projektion in der Relationenalgebra?

*stoff · Fundstelle richtig · Ähnlichkeit 0.903 · Claude*

**Projektion** wählt **Spalten** einer Tabelle aus. Sie reduziert also die Attribute, die im Ergebnis erhalten bleiben. **Selektion** wählt **Zeilen** aus, die einem bestimmten Kriterium entsprechen. Sie filtert also die Tupel, die im Ergebnis erscheinen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

Beide Operationen gehören zum minimalen System der Relationenalgebra, das aus sechs Operationen besteht: Projektion, Selektion, Kreuzprodukt, Vereinigung, Differenz und Umbenennung [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

## 8. Wie hängen SQL und die CRUD-Operationen zusammen? Welche SQL-Befehle entsprechen den einzelnen Operationen?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.897 · Claude*

SQL ist die Sprache, mit der in relationalen Datenbanken Datenbestände bearbeitet werden. Dazu gehören das Einfügen, Verändern, Löschen und Abfragen von Daten [Grundlegende Definitionen, 00:13:17 - 00:13:44, Folie 15].

CRUD fasst die vier Grundoperationen persistenter Speicher zusammen: create (Datensatz anlegen), read (Datensatz auslesen), update (Datensatz aktualisieren) und delete (Datensatz löschen) [Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17]. Daraus ergibt sich folgende Zuordnung der Operationen zu den SQL-Tätigkeiten aus Folie 15:

- **Create** entspricht dem Einfügen von Daten.
- **Read** entspricht dem Abfragen von Daten.
- **Update** entspricht dem Verändern von Daten.
- **Delete** entspricht dem Löschen von Daten.

Die CRUD-Operationen werden häufig über eine Persistenz-Schicht umgesetzt, die relationale Informationen auf eine objektorientierte Ebene hebt [Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17]. Egal, von welcher Schicht sie ausgelöst werden, werden die Operationen letztlich in der untersten Schicht ausgeführt, wo der direkte Zugriff auf die Datenbank erfolgt [Grundlegende Definitionen, 00:14:55 - 00:15:36, Folie 18].

Nicht behandelt werden in den Ausschnitten die konkreten SQL-Befehlsnamen für die einzelnen Operationen.

## 9. Wenn ich mein Datenbankmanagementsystem wechsle, muss ich dann mein komplettes Datenmodell neu erstellen?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.866 · Claude*

Die Vorlesungsausschnitte beantworten diese Frage nur teilweise:

- Das DBMS legt das zugrunde liegende Datenbankmodell fest, z. B. das relationale Modell, und bestimmt maßgeblich Funktionalität und Geschwindigkeit des Systems [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5]. Ein Wechsel des DBMS kann also das Modell betreffen.
- Datenmodelle sind in der Regel deutlich langlebiger als Software: „Daten sind stabil, Funktionen sind es nicht“. Daten sollten allen Anwendungen zur Verfügung stehen, die sie benötigen, und nicht nur einer bestimmten Anwendung gehören [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10].

Nicht behandelt wird in den Vorlesungen, ob und in welchem Umfang ein Datenmodell beim Wechsel des DBMS neu erstellt oder migriert werden muss.

## 10. Woher weiß ich bei der Erstellung eines ER-Diagramms, ob etwas ein eigener Entitätstyp oder nur ein Attribut sein sollte?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Die Ausschnitte erklären, was ein Entitätstyp und was ein Attribut ist, geben aber keine ausdrückliche Entscheidungsregel dafür, wie man beim Zeichnen eines ER-Diagramms entscheidet.

**Definitionen aus den Vorlesungen:**
- Ein **Entitätstyp** entspricht einer Klasse von individuell identifizierbaren Objekten, also einer Tabelle ([Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4]). Eine einzelne Entität ist eine konkrete Tabellenzeile ([Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7]).
- Ein **Attribut** ist eine Eigenschaft, die im Kontext zu einer Entität steht, also eine Spalte ([Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4]).

**Beispiel aus der Vorlesung:** Mitarbeiter und Projekt sind eigenständige Entitätstypen. Personalnummer, Vor- und Nachname sind Attribute des Mitarbeiters. Projektnummer, Name, Datum und Budget sind Attribute des Projekts. Die Beziehung „leitet“ ist 1:N ([Datenmodellierung mit ERD, 00:02:39 - 00:03:53, Folie 5]).

**Hinweis zu schwachen Entitätstypen:** Ein schwacher Entitätstyp kann nicht allein über seine Attribute identifiziert werden. Er braucht einen Fremdschlüssel auf den Primärschlüssel des starken Entitätstyps ([Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20]).

**Fazit:** Aus den Definitionen lässt sich ableiten: Was nur eine Eigenschaft eines Objekts beschreibt, ist ein Attribut. Was als eigenständiges, einzeln identifizierbares Objekt verstanden wird und mit anderen Objekten in Beziehung steht, ist ein Entitätstyp. Eine verbindliche Kriterienliste enthalten die Ausschnitte jedoch nicht. Dazu bräuchte man weiteres Material aus der Vorlesung.

## 11. Warum braucht man bei einer N:M-Beziehung eigentlich eine zusätzliche Tabelle?

*stoff · Fundstelle richtig · Ähnlichkeit 0.863 · Claude*

Eine N:M-Beziehung lässt sich in relationalen Datenbanken nicht direkt abbilden. Stattdessen wird sie über eine dritte Tabelle, die Verbindungstabelle (Verknüpfungsrelation), realisiert [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].

Die Verbindungstabelle enthält die Primärschlüssel beider Tabellen als Fremdschlüssel. Zusammen bilden sie ihren eigenen Primärschlüssel [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17]. Dadurch wird jede einzelne Zuordnung als eigener Datensatz festgehalten. Außerdem kann die Tabelle beziehungsspezifische Attribute speichern, etwa ein Anmelddatum oder eine Rollenbezeichnung [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].

Technisch entspricht eine N:M-Beziehung damit zwei 1:N-Beziehungen [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].

Die Ausschnitte erklären nicht ausdrücklich, warum eine direkte Abbildung ohne Verbindungstabelle nicht möglich ist.

## 12. Was ist der Unterschied zwischen einem Primärschlüssel, einem Fremdschlüssel und einem Schlüsselkandidaten?

*stoff · Fundstelle richtig · Ähnlichkeit 0.904 · Claude*

**Schlüsselkandidat:** Ein Attribut oder eine Attributkombination, die einen Datensatz eindeutig identifiziert. Ein Schlüsselkandidat kann prinzipiell einen Primärschlüssel bilden. Eine Tabelle hat oft mehrere Schlüsselkandidaten [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10]. Ein Schlüssel muss zudem minimal sein [Datenmodellierung mit ERD, 00:03:53 - 00:04:32, Folie 6].

**Primärschlüssel:** Aus den Schlüsselkandidaten wird genau einer als Primärschlüssel festgelegt [Datenmodellierung mit ERD, 00:03:53 - 00:04:32, Folie 6]. In der Praxis wählt man meist ein einfaches, oft künstliches Attribut. Im Beispiel Mitarbeiter wäre die Mitarbeiternummer geeigneter als der Name, weil zwei Mitarbeiter denselben Namen haben könnten [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10].

**Fremdschlüssel:** Die Ausschnitte definieren den Begriff nicht allgemein, zeigen aber seine Verwendung bei Beziehungen. Bei einer 1:1-Beziehung übernimmt Tabelle S den Primärschlüssel von Tabelle R als Fremdschlüssel, und dieser wird in S zugleich Primärschlüssel [Datenmodellierung mit ERD, 00:09:57 - 00:10:49, Folie 15]. Bei einer 1:N-Beziehung enthält die N-Seite den Fremdschlüssel, der auf die 1-Seite verweist. Tabelle S hat dabei trotzdem einen eigenen Primärschlüssel [Datenmodellierung mit ERD, 00:10:49 - 00:11:27, Folie 16].

**Zusammengefasst:**
- Schlüsselkandidat: jede mögliche eindeutige Kennung.
- Primärschlüssel: der eine ausgewählte Schlüsselkandidat einer Tabelle.
- Fremdschlüssel: ein Attribut, das den Primärschlüssel einer anderen Tabelle übernimmt, um Beziehungen abzubilden.

Eine allgemeine Definition des Fremdschlüssels wird in den Ausschnitten nicht gegeben.

## 13. Warum sollte man eine 1:1-Beziehung möglichst vermeiden und wann wäre sie trotzdem sinnvoll?

*stoff · Fundstelle richtig · Ähnlichkeit 0.861 · Claude*

Eine 1:1-Beziehung sollte meist vermieden werden, weil sich die Informationen, die so verknüpft sind, in der Regel ohne Weiteres in einer einzigen Tabelle speichern lassen [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].

Sinnvoll ist sie in zwei Fällen:
- **Aufteilung einer komplexen Tabelle:** Eine Tabelle wird aufgrund ihrer Komplexität in zwei Tabellen aufgeteilt [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].
- **Isolierung schützenswerter Daten:** Ein Teil der Tabelle wird aus Gründen der Zugriffsrechte, etwa des Datenschutzes, abgetrennt [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].

Laut Transkript kann auch die Performance ein Grund für die Trennung sein [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].

## 14. Wie würde ich eine Datenbank modellieren, in der Studierende mehrere Vorlesungen besuchen und für jede Vorlesung eine individuelle Note erhalten?

*stoff · Fundstelle richtig · Ähnlichkeit 0.887 · Claude*

Die Vorlesungen behandeln die Modellierung einer N:M-Beziehung zwischen Studierenden und Vorlesungen. Dafür gilt:

- **Entitäten:** Student mit Matrikelnummer als Primärschlüssel und Name. Vorlesung mit Vorlesungsnummer als Primärschlüssel und Titel [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19].
- **Beziehung „hört“:** Ein Student kann mehrere Vorlesungen hören, und eine Vorlesung kann von mehreren Studierenden besucht werden. Es handelt sich also um eine N:M-Beziehung [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4; Datenmodellierung mit ERD, 00:15:36 - 00:16:24, Folie 19].
- **Umsetzung:** Eine N:M-Beziehung wird durch eine eigenständige Relationstabelle realisiert, die die Matrikelnummer und die Vorlesungsnummer enthält [Datenmodellierung mit ERD, 00:14:25 - 00:15:35, Folie 19]. Die Tabelle „hört“ zeigt Zeilen wie 25403 / 5001 und 26120 / 5045 [Datenmodellierung mit ERD, 00:15:36 - 00:16:24, Folie 19].

Wie die individuelle Note pro Vorlesung modelliert wird, behandeln die vorliegenden Ausschnitte nicht. Naheliegend wäre, sie als zusätzliches Attribut in der Relationstabelle „hört“ zu führen, aber dazu finden sich in den Vorlesungen keine Angaben.

## 15. Was ist ein schwacher Entitätstyp und warum kann dieser nicht unabhängig von einem starken Entitätstyp existieren?

*stoff · Fundstelle richtig · Ähnlichkeit 0.917 · Claude*

Ein **schwacher Entitätstyp** kann nicht allein durch seine eigenen Attribute identifiziert werden. Er braucht einen Fremdschlüssel, der auf den Primärschlüssel des starken Entitätstyps verweist. Zusammen mit den übrigen Attributen bildet dieser Fremdschlüssel einen zusammengesetzten Primärschlüssel [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20]. Im Diagramm erkennt man schwache Entitätstypen an der doppelten Umrahmung [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

**Warum keine Existenz ohne den starken Entitätstyp?**
Der schwache Entitätstyp ist logisch und funktional an den starken Entitätstyp gebunden, von dem er strukturell abhängt. Die Verbindung ist daher existenziell notwendig: Ohne die zugehörige starke Entität ergibt die schwache Entität keinen Sinn [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20]. Die Folie vergleicht dies mit zwei Konzepten der Objektorientierung:

- **Komposition:** Ein Teil kann nur zusammen mit seinem Ganzen bestehen [Datenmodellierung mit ERD, 00:17:35 - 00:17:55, Folie 20].
- **Vererbung:** Die Existenz einer Unterklasse ohne die Oberklasse ergibt keinen Sinn [Datenmodellierung mit ERD, 00:17:35 - 00:17:55, Folie 20].

## 16. Was passiert mit den Bestellungen eines Kunden, wenn ich den Kunden aus der Datenbank lösche? Welche Möglichkeiten habe ich dabei?

*stoff · Fundstelle richtig · Ähnlichkeit 0.855 · Claude*

Die Ausschnitte beantworten Ihre Frage nur teilweise.

Beim Anlegen eines Fremdschlüssels können Sie festlegen, was beim Löschen eines Eintrags in der Elterntabelle mit den verknüpften Einträgen der Kindtabelle geschehen soll. Dafür gibt es die Option **ON DELETE** [Datenmodellierung mit ERD, 00:23:06 - 00:23:58, Folie 28]. Als Aktionen nennt die Folie **CASCADE**, **SET NULL**, **NO ACTION** und **RESTRICT** [Datenmodellierung mit ERD, 00:23:06 - 00:23:58, Folie 28]. Die Ausschnitte nennen diese Aktionen nur, erklären sie aber nicht. Die Erläuterungen sollen auf den folgenden Folien kommen, die hier nicht vorliegen.

Ein verwandtes Beispiel aus der Bank: Wird ein Kunde gelöscht, müssen seine Konten und Depots ebenfalls gelöscht werden [Datenmodellierung mit UML, 00:01:58 - 00:02:26, Folie 6]. Dieses Beispiel betrifft jedoch Konten und Depots, nicht Bestellungen.

Wie Bestellungen beim Löschen eines Kunden behandelt werden und welche der vier Aktionen dafür passt, wird in den bereitgestellten Ausschnitten nicht behandelt.

## 17. Kann eine Tabelle gleichzeitig mehrere Fremdschlüssel besitzen, die auf dieselbe Tabelle verweisen? Wie würde man beispielsweise eine Vorgesetztenbeziehung modellieren?

*stoff · Fundstelle richtig · Ähnlichkeit 0.899 · Claude*

**Ja.** Eine Tabelle kann mehrere Fremdschlüssel besitzen, die auf dieselbe Tabelle verweisen. Das geschieht bei einer reflexiven N:M-Beziehung: Dafür wird eine eigene Verknüpfungstabelle benötigt, die zwei Fremdschlüssel enthält, die beide auf dieselbe Tabelle verweisen [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

**Modellierung einer Vorgesetztenbeziehung:**

1. **Grundtabelle:** Die Tabelle `Personal` erfasst die Mitarbeitenden mit ihrer Personalnummer sowie Angaben wie Vorname und Nachname [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].
2. **Verknüpfungstabelle:** Für die Beziehung `IstVorgesetzterVon` wird eine separate Tabelle `IstChefVon` angelegt. Sie enthält die beiden Spalten `Vorgesetzter` und `Untergebener` [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].
3. **Fremdschlüssel:** Beide Spalten sind Fremdschlüssel, die auf die Spalte `Personalnummer` der Tabelle `Personal` verweisen [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].
4. **Primärschlüssel:** Die Kombination aus `Vorgesetzter` und `Untergebener` bildet den zusammengesetzten Primärschlüssel von `IstChefVon` [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

Die Verknüpfungstabelle ist nötig, weil die Beziehung als N:M-Beziehung innerhalb derselben Tabelle behandelt wird. Eine Person kann also mehrere Untergebene haben, und eine Person kann mehrere Vorgesetzte haben [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].

Die Vorlesungsausschnitte behandeln nicht, wie man Vorgesetztenbeziehungen modelliert, wenn sie nur 1:N sind.

## 18. Was unterscheidet die Chen-Notation von der Krähenfußnotation und kann man mit beiden dieselben Sachverhalte darstellen?

*stoff · Fundstelle richtig · Ähnlichkeit 0.867 · Claude*

**Unterschied in der Darstellung:**
Bei der **Chen-Notation** werden Entitäten als Rechtecke und Beziehungen als Rauten dargestellt. Die Kardinalitäten stehen direkt an den Linien [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23]. Bei der **Krähenfuß-Notation** (Martin-Notation) werden Kardinalitäten durch Symbole an den Linienenden ausgedrückt: ein kleiner Kreis für „optional“, ein senkrechter Strich für „genau 1“ und ein Krähenfuß für „viele“ [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23]. Die Krähenfuß-Notation gilt als weit verbreitet im Information Engineering [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22].

**Können beide dasselbe darstellen?**
Ja. Die Vorlesung zeigt denselben Sachverhalt („Person geboren in Ort“) in mehreren Notationen. Entitäten, Beziehungen und Kardinalitäten lassen sich in allen Darstellungsformen wiederfinden, nur die grafische Form unterscheidet sich [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23]. Im Chen-Beispiel bedeutet die Kardinalität: Einer Person ist genau ein Geburtsort zugeordnet, einem Ort sind dagegen viele Personen zugeordnet [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23].

**Hinweis:** Wie genau Beziehungen in der Krähenfuß-Notation grafisch dargestellt werden, wird in den vorliegenden Ausschnitten nicht erläutert.

## 19. Warum muss man Datenbanken überhaupt normalisieren? Was wäre so schlimm daran, alles in einer großen Tabelle zu speichern?

*stoff · Fundstelle richtig · Ähnlichkeit 0.890 · Claude*

In einer großen Tabelle werden Daten mehrfach gespeichert, und das führt zu mehreren Problemen:

- **Redundanz:** Ein Kunde mit mehreren Datensätzen hat seine Adresse an mehreren Stellen gespeichert. Ändert sich die Adresse, müssten alle Vorkommen angepasst werden. Passiert das nicht vollständig, entstehen veraltete oder widersprüchliche Informationen [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].
- **Datenbank-Anomalien:** Solche inkonsistenten Daten werden als Datenbank-Anomalien bezeichnet [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].
- **Unnötiger Speicherplatz:** Mehrfach gespeicherte Daten belegen unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Normalisierung verteilt die Attribute auf mehrere Tabellen, die über Primär- und Fremdschlüssel verbunden sind. Das vermeidet diese Probleme [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23].

Der Preis dafür sind mehr Tabellen, und Abfragen werden komplexer, weil Daten über Verbindungen zusammengeführt werden müssen [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23]. Die dritte Normalform gilt in der Vorlesung als guter Kompromiss zwischen Konsistenz und Performance und reicht für die meisten Anwendungen aus [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23].

## 20. Kannst du mir den Unterschied zwischen der ersten, zweiten und dritten Normalform anhand eines einfachen Beispiels erklären?

*stoff · Fundstelle richtig · Ähnlichkeit 0.865 · Claude*

Die Ausschnitte erklären die **2NF** und die **3NF**. Zur **1NF** gibt es nur einen Verweis, aber keine Definition.

**2NF:** Ein Relationstyp ist in der 2NF, wenn er in der 1NF ist und jedes Nichtschlüsselattribut vom **vollen** Primärschlüssel abhängt, nicht nur von einem Teil davon [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Besteht der Schlüssel aus zwei Spalten und hängt ein Attribut nur von einer davon ab, liegt eine partielle Abhängigkeit vor, die die 2NF verletzt [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9].

**3NF:** Ein Relationstyp ist in der 3NF, wenn er in der 2NF ist und kein Nichtschlüsselattribut transitiv von einem anderen Nichtschlüsselattribut abhängt [Normalisierung und Normalformen, 00:10:08 - 00:10:43, Folie 17]. Alle Werte sollen also direkt vom Primärschlüssel abhängen, nicht über Umwege.

**Beispiel aus den Vorlesungen:** In einer Kundentabelle mit Kundennummer, Kundentyp, Name, Firmenname und Anschrift hängt die Frage, ob Name oder Firmenname gefüllt ist, vom Kundentyp ab und nicht direkt von der Kundennummer. Das ist eine transitive Abhängigkeit und verletzt die 3NF [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18]. Ähnlich verhält es sich mit Adressdaten, die sowohl bei Kunden als auch bei Lieferanten vorkommen. Sie führen zu Redundanz und ebenfalls zu einer Verletzung der 3NF [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20].

**Kurz gesagt:** Die 2NF verlangt, dass jedes Attribut den ganzen Schlüssel betrifft. Die 3NF verlangt zusätzlich, dass kein Attribut nur über ein anderes Nichtschlüsselattribut vom Schlüssel abhängt.

**Nicht behandelt:** Die Definition der 1NF und ein Beispiel dafür sind in den Ausschnitten nicht enthalten.

## 21. Was bedeutet es, dass ein Attribut atomar sein muss? Darf ich mehrere Telefonnummern in einer einzigen Zelle speichern?

*stoff · Fundstelle richtig · Ähnlichkeit 0.859 · Claude*

**Atomar** bedeutet, dass jeder Wert einzeln in einem Datenfeld steht. Eine Tabelle erfüllt die Erste Normalform (1NF), wenn alle Informationen atomar vorliegen, also jede Information eine eigene Spalte bekommt [Normalisierung und Normalformen, 00:03:09 - 00:03:36, Folie 6]. Im Transkript heißt es dazu: „Keine Listen in einer Zelle, keine zusammengesetzten Adressfelder.“ Stattdessen werden Straße, Hausnummer, Postleitzahl und Ort jeweils separat gespeichert [Normalisierung und Normalformen, 00:03:09 - 00:03:36, Folie 6].

Du darfst also **keine mehreren Telefonnummern in einer einzigen Zelle** speichern, weil das eine Liste in einem Feld wäre und die 1NF verletzt.

Die Ausschnitte beschreiben nicht, wie man eine variable Anzahl von Telefonnummern konkret modelliert, etwa durch eine eigene Tabelle. Dazu bitte in den Vorlesungsunterlagen nachschauen.

## 22. Was ist der Unterschied zwischen einer partiellen und einer transitiven Abhängigkeit?

*stoff · Fundstelle richtig · Ähnlichkeit 0.852 · Claude*

In den Vorlesungen wird nur die **transitive Abhängigkeit** erklärt. Die **partielle Abhängigkeit** wird in den Ausschnitten nicht behandelt.

**Transitive Abhängigkeit:** Ein Attribut hängt nicht direkt vom Primärschlüssel ab, sondern indirekt über ein anderes Nichtschlüssel-Attribut. Im Beispiel entscheidet der Kundentyp, ob Vorname/Nachname oder Firmenname relevant sind. Diese indirekte Abhängigkeit verletzt die dritte Normalform [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18]. Die Lösung besteht darin, Privatkunde und Geschäftskunde in eigene Tabellen auszulagern, die über die Kundennummer verbunden sind [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19].

Auch die Adressdaten werden als transitive Abhängigkeit beschrieben, weil sie nicht direkt vom Primärschlüssel abhängen und mehrfach auftreten [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20]. Eine Zwischenabhängigkeit zwischen PLZ und Ort führt zur Auslagerung in eine Adress-Tabelle [Normalisierung und Normalformen, 00:12:37 - 00:13:07, Folie 22; Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

Zur **partiellen Abhängigkeit** (Abhängigkeit von nur einem Teil eines zusammengesetzten Schlüssels, relevant für die 2. Normalform) finden sich in diesen Ausschnitten keine Aussagen. Ein Vergleich beider Begriffe ist daher anhand der bereitgestellten Folien nicht möglich.

## 23. Wenn meine Tabelle nur einen einfachen Primärschlüssel besitzt und bereits in der ersten Normalform ist, befindet sie sich dann automatisch in der zweiten Normalform?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Ja, in diesem Fall ist die Tabelle automatisch in der zweiten Normalform (2NF). Das ergibt sich aus der Definition und dem Begriff des Primärschlüssels:

- Eine Tabelle ist in der 2NF, wenn sie in der 1NF ist und jedes Nichtschlüsselattribut vom **vollen** Primärschlüssel abhängt, nicht nur von einem Teil davon [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9].
- Eine partielle Abhängigkeit entsteht nur, wenn ein Attribut von einem Teil des Schlüssels abhängt. Das setzt einen zusammengesetzten Schlüssel voraus. Die Vorlesung beschreibt sie genau für diesen Fall: „Wenn der Primärschlüssel beispielsweise aus zwei Spalten besteht, dürfen die restlichen Spalten nicht nur von einer dieser beiden Spalten abhängig sein“ [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Auch der Schritt „Die restlichen Attribute dürfen nicht nur von einem Teil eines zusammengesetzten Primärschlüssels abhängen“ bezieht sich auf zusammengesetzte Schlüssel [Normalisierung und Normalformen, 00:06:04 - 00:06:37, Folie 10].
- Ein einfacher Primärschlüssel besteht dagegen aus nur einem einzigen Attribut [Datenmodellierung mit ERD, 00:05:04 - 00:05:51, Folie 8]. Da es keinen Teil des Schlüssels gibt, von dem ein Attribut allein abhängen könnte, kann es keine partielle Abhängigkeit geben.

Wenn die Tabelle also bereits in der 1NF ist und nur einen einfachen Primärschlüssel hat, erfüllt sie automatisch die Bedingung der 2NF.

Hinweis: Die Vorlesung formuliert diesen Schluss nicht ausdrücklich. Er folgt aus den genannten Definitionen.

## 24. Welche konkreten Probleme können entstehen, wenn die Adresse eines Kunden bei jeder seiner Bestellungen erneut gespeichert wird?

*stoff · Fundstelle richtig · Ähnlichkeit 0.862 · Claude*

Wenn die Adresse eines Kunden bei jeder Bestellung erneut gespeichert wird, ergeben sich vor allem folgende Probleme:

1. **Inkonsistente Daten bei Änderungen:** Ändert sich die Adresse, müssen alle gespeicherten Vorkommen manuell angepasst werden. Geschieht das nicht vollständig, entstehen veraltete oder widersprüchliche Informationen, sogenannte Datenbank-Anomalien [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

2. **Unnötige Redundanz:** Dieselben Adressdaten liegen mehrfach vor. Das ist vermeidbare Redundanz, und die Normalisierung soll sie gerade verhindern [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

3. **Verschwendeter Speicherplatz:** Die mehrfache Speicherung derselben Daten belegt unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

4. **Verletzung der dritten Normalform:** Die Adressdaten hängen nicht direkt vom Primärschlüssel ab, sondern bilden ein eigenes Datenobjekt. Durch ihr mehrfaches Auftreten entsteht Redundanz, die gegen die 3NF verstößt [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20].

Als Lösung schlägt die Vorlesung eine zentrale Adress-Tabelle vor. Kunden verweisen dann nur noch über eine Adress-ID auf die Adresse, sodass jede Adresse nur einmal gespeichert wird [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

Die Vorlesung benennt die einzelnen Anomalieformen (z. B. Änderungs-, Einfüge- und Löschanomalie) nicht ausdrücklich.

## 25. Wenn ich alle Tabellen normalisiere und dadurch immer mehr Tabellen entstehen, wird meine Datenbank dann nicht irgendwann langsamer?

*stoff · Fundstelle richtig · Ähnlichkeit 0.884 · Claude*

Die Vorlesung sagt dazu Folgendes: Normalisierung führt zu mehr Tabellen, die über Primär- und Fremdschlüssel verbunden sind. Dadurch werden Abfragen komplexer [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23]. Als Kompromiss wird die dritte Normalform genannt. Sie gewährleistet Konsistenz und Effizienz, ohne die Performance unnötig zu belasten, und gilt in der Praxis für die meisten Anwendungen als ausreichend [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23].

Nicht vollständig geklärt wird, ob und wie stark die Datenbank tatsächlich langsamer wird, etwa durch Verbindungsoperationen (Joins) bei Abfragen. Die Vorlesung stellt diese Frage zwar, beantwortet sie aber nicht mit konkreten Aussagen zur Performance.

## 26. In der Vorlesung wurde erwähnt, dass man die zweite Normalform teilweise schon durch die Erstellung eines ER-Diagramms erreicht. Bedeutet das, dass ein gutes ER-Diagramm die Normalisierung überflüssig macht?

*stoff · Fundstelle richtig · Ähnlichkeit 0.886 · Claude*

Die Ausschnitte beantworten diese Frage nur teilweise. Laut Folie 9 wird die 2NF „meistens schon indirekt erreicht, wenn der Datenbankentwickler mit der Erstellung eines ER-Diagramms beschäftigt ist“ [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Das Wort „meistens“ spricht dafür, dass dies nicht immer der Fall ist.

Die 2NF verlangt, dass sich ein Relationstyp in der 1NF befindet und dass jedes Attribut vom vollen Primärschlüssel abhängt, nicht nur von einem Teil davon [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Im Transkript wird dazu erläutert, dass bei einem zweispaltigen Primärschlüssel eine Abhängigkeit von nur einer der beiden Spalten eine partielle Abhängigkeit ist, die der 2NF widerspricht [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9, Transkript].

Ob ein gutes ER-Diagramm die Normalisierung insgesamt überflüssig macht, wird in den Ausschnitten nicht behandelt. Ebenso fehlen Aussagen zu höheren Normalformen wie der 3NF.

## 27. Gibt es Situationen, in denen es sinnvoll ist, bewusst gegen eine Normalform zu verstoßen, beispielsweise bei einem Data Warehouse?

*teilweise · ABGELEHNT · Ähnlichkeit 0.854 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind die nullte Normalform als unnormalisierte Tabelle [Normalisierung und Normalformen, 00:01:50 - 00:02:20, Folie 4] und die Vermeidung doppelter Daten durch eine zentrale Adresstabelle in der dritten Normalform [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

## 28. Warum verwendet man bei der Datenmodellierung UML-Klassendiagramme, obwohl UML eigentlich auch zur Softwaremodellierung gedacht ist?

*stoff · Fundstelle richtig · Ähnlichkeit 0.894 · Claude*

Die Vorlesung nennt mehrere Gründe, warum UML-Klassendiagramme für die Datenmodellierung genutzt werden:

- **Standard für Datenstrukturen:** UML-Klassendiagramme gelten heute als Standard zur Modellierung von Datenstrukturen. Sie werden in ISO-Normen als zeitgemäßer Ersatz für klassische ER-Diagramme empfohlen. [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22]
- **Fokus auf Daten:** Für die Datenmodellierung werden nur Klassenattribute und Beziehungen betrachtet. Operationen und Methoden sind dabei unbedeutend. [Datenmodellierung mit UML, 00:00:00 - 00:00:53, Folie 2]
- **Übergang zur Umsetzung:** Die verwendeten Datentypen (z. B. int, String, Date, BigDecimal) erleichtern die spätere Umsetzung in Java oder in relationalen Datenbanken. [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3]
- **Lesbarkeit und Multiplizitäten:** Klassen, Attribute und Assoziationen mit Multiplizitäten und Leserichtungen machen Beziehungen zwischen Entitäten gut lesbar. [Datenmodellierung mit UML, 00:00:00 - 00:00:53, Folie 2; Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4]

Warum Daten eine eigene, langlebige Modellierung brauchen, erklärt die Vorlesung ebenfalls: Daten sind stabil, Funktionen sind es nicht, und Daten bleiben oft auch dann nutzbar, wenn die Software ersetzt wird. [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10]

Nicht behandelt wird, wie sich die ursprüngliche Ausrichtung von UML auf die Softwaremodellierung zum Einsatz für Datenmodelle verhält. Die Vorlesung begründet also die Nutzung, geht aber nicht auf diesen Widerspruch selbst ein.

## 29. Was ist der Unterschied zwischen einer Assoziation, einer Aggregation und einer Komposition?

*stoff · Fundstelle richtig · Ähnlichkeit 0.890 · Claude*

**Assoziation** ist die allgemeine Beziehung zwischen Klassen. Objekte der einen Klasse können auf Objekte der anderen zugreifen, wofür eine Referenz nötig ist [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Hat die Beziehung eigene Attribute, wird sie als Assoziationsklasse modelliert, z. B. der Rabatt zwischen Lieferant und Produkt [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

**Aggregation** ist eine Teil-Ganzes-Beziehung, bei der das Teil auch ohne das Ganze existieren kann [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14]. Beispiele:
- Dreieck und Punkte: Ein Dreieck besteht aus genau 3 Punkten, ein Punkt kann aber allein existieren [Datenmodellierung mit UML, 00:07:10 - 00:07:28, Folie 15].
- Auto und Räder: Ein Rad kann auch eingelagert sein, ohne an einem Auto montiert zu sein [Datenmodellierung mit UML, 00:07:10 - 00:07:28, Folie 15].

**Komposition** ist eine Teil-Ganzes-Beziehung mit starker Abhängigkeit: Das Teil kann nicht ohne das Ganze existieren. Wird das Ganze gelöscht, wird auch das Teil gelöscht [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14]. Beispiele:
- Verzeichnis und Dateien: Wird das Verzeichnis gelöscht, werden auch all seine Dateien gelöscht [Datenmodellierung mit UML, 00:07:32 - 00:07:56, Folie 16].
- Haus und Räume: Ein Raum kann nicht ohne Haus existieren [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14].

**Kurz gesagt:** Bei der Assoziation geht es um eine allgemeine Verbindung, bei der Aggregation um ein lockeres Ganzes mit unabhängigen Teilen und bei der Komposition um ein Ganzes mit existenzabhängigen Teilen.

Die Ausschnitte enthalten keine ausdrückliche Aussage darüber, ob Aggregation und Komposition als Sonderformen der Assoziation gelten.

## 30. Ich verstehe die Multiplizitäten nicht ganz. Was ist der Unterschied zwischen 0..*, 1..* und 0..1?

*stoff · Fundstelle richtig · Ähnlichkeit 0.873 · Claude*

Die drei Multiplizitäten unterscheiden sich in der **Untergrenze** (muss das Objekt in Beziehung stehen?) und der **Obergrenze** (wie viele Objekte sind höchstens erlaubt?):

- **0..\*** (Kann-Assoziation): Das Objekt kann, muss aber nicht in Beziehung stehen. Es sind keine oder beliebig viele Objekte erlaubt. Der Stern steht für „beliebig viele“ [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4].
- **1..\*** (Muss-Assoziation): Das Objekt muss mindestens eine Beziehung haben, nach oben ist die Anzahl offen. Die Vorlesung beschreibt dieses Prinzip mit Kombinationen wie „3 bis Stern“, die verpflichtende Beziehungen angeben [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4]. Dass „1..\*“ genau so zu lesen ist, ergibt sich aus diesem Muster; die Folie nennt dieses Beispiel nicht ausdrücklich.
- **0..1** (Kann-Assoziation mit Obergrenze): Das Objekt kann in höchstens eine Beziehung eingehen, es ist aber auch keine nötig. Die Eins steht für „genau ein Objekt“ [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4].

**Beispiel Simultan-Schach:** Ein Spieler spielt zwischen einer und acht Partien gleichzeitig, also eine Beziehung mit Multiplizität 1..8. Jede Partie besteht aus genau zwei Spielern [Datenmodellierung mit UML, 00:01:41 - 00:01:58, Folie 5].

Kurz gesagt: Die Null bedeutet „Beziehung ist optional“, die Eins als Untergrenze bedeutet „Beziehung ist Pflicht“, und die Eins als Obergrenze bedeutet „höchstens ein Objekt“. Der Stern ist eine unbeschränkte Obergrenze.

## 31. Was bedeutet die Navigierbarkeit einer Assoziation und welchen Einfluss hat sie auf die spätere Implementierung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.888 · Claude*

**Navigierbarkeit** legt fest, in welche Richtung eine Assoziation durchlaufen werden kann. Ist eine Assoziation von A nach B navigierbar, können Objekte von A auf Objekte von B zugreifen, aber nicht notwendigerweise umgekehrt [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Bidirektional bedeutet, dass beide Richtungen möglich sind. Ist die Navigierbarkeit unspezifiziert, trifft das Diagramm keine Aussage über die Richtung [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].

**Einfluss auf die Implementierung:**

- Jeder Zugriff erfolgt über einen Methodenaufruf. Deshalb muss ein A-Objekt eine Referenz auf ein B-Objekt besitzen [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].
- Muss ein K3-Objekt ein K4-Objekt kennen können, braucht es dafür eine Referenz auf ein K4-Objekt. Diese Referenz darf auch null sein. Die Kenntnis ist damit bereits realisiert [Datenmodellierung mit UML, 00:03:20 - 00:04:00, Folie 8].
- Ein Beispiel: „Jedes Tier hat einen Namen“ bedeutet, dass jedes Tier-Objekt bei seiner Erstellung eine Referenz „name“ auf ein String-Objekt besitzt [Datenmodellierung mit UML, 00:03:20 - 00:04:00, Folie 8].
- Eine Multiplizität größer als 1 wird im Code über ein Array oder eine Collection gespeichert [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4].

Die Navigierbarkeit bestimmt also, in welche Klassen Referenzen eingebaut werden müssen. Bei einseitiger Navigierbarkeit braucht nur eine Klasse eine Referenz auf die andere, bei bidirektionaler Navigierbarkeit beide.

## 32. Wann benötigt man eine Assoziationsklasse anstelle einer gewöhnlichen Assoziation?

*stoff · Fundstelle richtig · Ähnlichkeit 0.870 · Claude*

Eine Assoziationsklasse benötigt man, wenn die Verbindung zwischen zwei Klassen **eigene Attribute** besitzt. Diese Zusatzinformationen lassen sich weder dem einen noch dem anderen Objekt eindeutig zuordnen, sondern gehören zur Verbindung selbst. Deshalb werden sie in einer eigenen Klasse hinterlegt, die die beiden Objekte verbindet [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

Beispiel: Ein Lieferant liefert ein Produkt zu einem individuellen Rabatt, der von der Menge abhängt. Der Rabatt gehört weder zum Lieferanten noch zum Produkt, sondern zur Beziehung zwischen beiden [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

## 33. Wie würde man einen Kunden modellieren, der entweder Privatkunde oder Geschäftskunde sein kann? Wäre hier eine Vererbung sinnvoll?

*stoff · Fundstelle richtig · Ähnlichkeit 0.866 · Claude*

Die Ausschnitte beantworten die Frage nur teilweise. Sie zeigen aber zwei passende Modellierungsansätze:

- **Vererbung:** In der UML wird ein Oberbegriff immer weiter spezifiziert. Als Beispiel nennt die Vorlesung die Oberklasse Person mit den Unterklassen Kunde, Mitarbeiter, Student und Lieferant [Datenmodellierung mit UML, 00:05:18 - 00:05:45, Folie 12]. Übertragen auf Ihre Frage ergäbe sich eine Oberklasse Kunde mit den Unterklassen Privatkunde und Geschäftskunde.

- **Aufteilung in Tabellen:** Im Normalisierungsbeispiel bleibt die allgemeine Tabelle Kunde mit Kundennummer und Anschrift erhalten. Privatkunde (Vorname, Nachname) und Geschäftskunde (Firmenname) werden als spezialisierte Tabellen über die Kundennummer verbunden [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19]. Diese Struktur entspricht einer Oberklasse mit Unterklassen.

Ob Vererbung für einen „entweder oder“-Kunden sinnvoll ist, wird in den Ausschnitten nicht beantwortet. Die LinADI-Vorlesung erklärt nur, dass die Vereinigung mit Punkt verwendet wird, wenn die beiden Mengen disjunkt sind, also keinen Schnitt haben [LinADI 1b, 00:31:30 - 00:32:31]. Das ist eine Analogie zur Ausschließlichkeit, aber keine Aussage zur UML-Modellierung.

Nicht behandelt wird in den Ausschnitten, wie die Bedingung „nur Privat- oder nur Geschäftskunde“ in einem Klassendiagramm notiert wird und ob Vererbung dafür gegenüber einer Tabellenaufteilung vorzuziehen ist.

## 34. Wie lässt sich eine Komposition aus einem UML-Klassendiagramm mithilfe von Fremdschlüsseln und Löschregeln in einer relationalen Datenbank umsetzen?

*teilweise · Fundstelle fehlt/falsch · Ähnlichkeit 0.872 · Claude*

Die Ausschnitte behandeln Komposition und Löschregeln nicht. Sie beschreiben aber die Grundlagen, auf denen die Umsetzung mit Fremdschlüsseln aufbaut:

- **UML-Assoziationen:** Eine Assoziation ist zunächst eine „kennt“-Beziehung. Die Multiplizität legt fest, wie viele Objekte ein Objekt kennen kann oder muss [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4].
- **Fremdschlüssel bei 1:N-Beziehungen:** Die Ausschnitte zeigen dies nur für N:M-Beziehungen. Dort wird eine eigene Verknüpfungsrelation angelegt, die die Primärschlüssel beider Relationen als Fremdschlüssel enthält [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].
- **Verbindungstabelle:** Eine N:M-Beziehung lässt sich nicht direkt abbilden. Die Verbindungstabelle enthält die Fremdschlüssel beider Tabellen, die zusammen den Primärschlüssel bilden. Dadurch entstehen technisch zwei 1:N-Beziehungen [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].

Nicht behandelt werden in den Vorlesungsausschnitten die UML-Komposition selbst (als besondere Form der Assoziation mit Ganzes-Teil-Beziehung) und die Löschregeln für Fremdschlüssel, also welches Verhalten beim Löschen des übergeordneten Datensatzes gelten soll.

## 35. Kann man jede Vererbung aus einem UML-Klassendiagramm auch in einem relationalen Datenbankmodell abbilden?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.881 · Claude*

Die Ausschnitte erklären das Konzept der Vererbung, aber nicht, wie sie in einem relationalen Datenbankmodell umgesetzt wird.

- Vererbung ist eine Generalisierung bzw. Spezialisierung: Die Oberklasse enthält die gemeinsamen Merkmale, die Unterklassen verfeinern oder ergänzen sie. Ein Objekt der Unterklasse ist zugleich ein Objekt der Oberklasse. In UML wird dies durch einen Pfeil mit weißer Spitze von der Unterklasse zur Oberklasse dargestellt [Datenmodellierung mit UML, 00:04:50 - 00:05:18, Folie 11].
- Die UML-Klassendiagramme sollen spätere Umsetzungen in Java oder relationalen Datenbanken erleichtern [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

Nicht behandelt wird, ob und wie sich eine Vererbungshierarchie in Tabellen abbilden lässt, etwa durch eine gemeinsame Tabelle, getrennte Tabellen pro Klasse oder Tabellen nur für die Unterklassen. Dazu müsste die Vorlesung zur Umsetzung von UML-Modellen in relationale Schemata herangezogen werden.

## 36. Wann sollte ich lieber ein ER-Diagramm und wann ein UML-Klassendiagramm zur Datenmodellierung verwenden?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.902 · Claude*

Die Ausschnitte nennen mehrere Unterschiede, aber keine eindeutige Entscheidungsregel.

**ER-Modell:**
- Es gilt als de-facto-Standard für die Datenmodellierung und dient dazu, einen relevanten Ausschnitt der realen Welt zu beschreiben [Datenmodellierung mit ERD, 00:00:00 - 00:00:57, Folie 2].
- In der konzeptionellen Phase hilft es bei der Verständigung zwischen Anwendern und Entwicklern. In der Implementierungsphase ist es die Grundlage für das Design der meist relationalen Datenbank [Datenmodellierung mit ERD, 00:00:00 - 00:00:57, Folie 2].
- Es stellt nur die Daten dar, nicht die Funktionen oder Methoden [Datenmodellierung mit ERD, 00:00:57 - 00:01:46, Folie 3].

**UML-Klassendiagramm:**
- Es gilt heute als Standard zur Modellierung von Datenstrukturen. ISO-Normen empfehlen es als zeitgemäßen Ersatz für klassische ER-Diagramme [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22].
- Für die Datenmodellierung sind Operationen und Methoden unbedeutend. Wichtig sind Klassen, Attribute und Beziehungen [Datenmodellierung mit UML, 00:00:00 - 00:00:53, Folie 2].
- Attribute erhalten Java-Datentypen. Das erleichtert die spätere Umsetzung in Java oder in relationalen Datenbanken [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

**Vergleich:** Beide Modelle sind in ihrer Ausdrucksstärke vergleichbar [Datenmodellierung mit ERD, 00:00:57 - 00:01:46, Folie 3].

Welches Modell in welcher Situation die bessere Wahl ist, wird in den bereitgestellten Ausschnitten nicht behandelt.

## 37. Wie funktioniert eine Vektordatenbank und warum wird sie bei RAG-Systemen in Verbindung mit Large Language Models eingesetzt?

*fremd · richtig abgelehnt · Ähnlichkeit 0.849 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind das relationale Datenbanksystem mit Tabellen und Indizes, der interne Aufbau eines DBMS sowie die Einführung in lineare Algebra und Geometrie.

## 38. Wie funktioniert der CAP-Satz bei verteilten Datenbanksystemen und warum kann man bei einer Netzwerkpartition nicht gleichzeitig vollständige Konsistenz und Verfügbarkeit garantieren?

*fremd · richtig abgelehnt · Ähnlichkeit 0.853 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind der Transaktionsmanager, der Lock-Manager und der Recovery-Manager [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

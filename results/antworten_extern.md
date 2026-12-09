# Antworten auf die Testfragen (testfragen_extern.csv)

## 1. Was ist eigentlich der Unterschied zwischen einer Datenbank, einem Datenbankmanagementsystem und einem Datenbanksystem?

*stoff · Fundstelle richtig · Ähnlichkeit 0.919 · Claude*

Laut den Vorlesungen besteht der Unterschied wie folgt:

- **Datenbank (DB)** ist die Menge der zu verwaltenden Daten selbst, auch „Datenbasis“ genannt [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].
- **Datenbankmanagementsystem (DBMS)** ist die Verwaltungssoftware. Es organisiert die strukturierte Speicherung, kontrolliert alle lesenden und schreibenden Zugriffe, legt das Datenbankmodell fest und bestimmt maßgeblich Funktionalität und Geschwindigkeit [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5]. Es vermittelt zwischen der Datenbasis und den Programmen bzw. Benutzenden [Grundlegende Definitionen, 00:01:15 - 00:01:39, Folie 3].
- **Datenbanksystem (DBS)** ist das Gesamtsystem zur elektronischen Datenverwaltung. Es besteht aus dem DBMS und der Datenbank (DB) [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].

Kurz gesagt: Das DBS ist das Ganze, es besteht aus dem DBMS (Software) und der DB (Daten). Die Datenbank ist also nur ein Teil des Datenbanksystems.

## 2. Warum sollte ich eine relationale Datenbank verwenden, wenn ich meine Daten auch einfach in einer Excel-Tabelle speichern kann?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.881 · Claude*

Die Vorlesungen beantworten diese Frage nur teilweise. Sie erklären, dass eine relationale Datenbank Informationen in Tabellen (Relationen) speichert, die über Primär- und Fremdschlüssel miteinander verknüpft sind, und dass ein Datenbankmanagementsystem Lese- und Schreibzugriffe kontrolliert und die Leistung des Systems bestimmt [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7] [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].

Ein zentraler Vorteil ergibt sich aus der Normalisierung: Ein Datenbankschema mit Redundanzen kann dazu führen, dass Änderungen nur teilweise durchgeführt werden und dadurch widersprüchliche Daten (sogenannte Datenbank-Anomalien) entstehen. Durch die Aufteilung der Attribute in mehrere Tabellen nach Normalisierungsregeln lassen sich vermeidbare Redundanzen beseitigen [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Außerdem erlaubt die Relationenalgebra, Tabellen zu verknüpfen, zu filtern und komplexere Abfragen zu formulieren [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

Nicht behandelt wird in den Vorlesungen der direkte Vergleich mit Excel, etwa hinsichtlich Benutzerfreundlichkeit, Mehrbenutzerzugriff oder Datenmengen.

## 3. Was bedeutet es, wenn Daten persistent und konsistent gespeichert werden?

*stoff · Fundstelle richtig · Ähnlichkeit 0.847 · Claude*

Die Ausschnitte beantworten die Frage nur teilweise: Sie erklären, was Konsistenz und Persistenz im Rahmen eines Datenbanksystems bedeuten, gehen aber nicht ausdrücklich auf beide Begriffe in Bezug auf ihre genaue Umsetzung ein.

Laut Vorlesung soll ein Datenbanksystem große Datenmengen **widerspruchsfrei (konsistent)** und **dauerhaft (persistent)** speichern [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].

- **Konsistent** bedeutet, dass die Daten keine Widersprüche enthalten. Ein Beispiel dafür sind Redundanzen: Wird dieselbe Information mehrfach gespeichert und nur teilweise geändert, können Daten veraltet oder widersprüchlich werden [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].
- **Persistent** bedeutet, dass die Daten dauerhaft verfügbar bleiben, also über den Zeitpunkt der Speicherung hinaus erhalten bleiben [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].

Zur Sicherung von Konsistenz bei Transaktionen überwacht der Transaktionsmanager, dass zusammenhängende Befehle vollständig und korrekt ausgeführt werden, und macht bei Teilfehlern alles rückgängig [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6]. Der Recovery-Manager sorgt dafür, dass das System nach einem Fehler, etwa einem Stromausfall, wieder in einen korrekten Zustand zurückkehren kann [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

In den vorliegenden Ausschnitten nicht behandelt wird, wie genau Persistenz technisch auf Speichermedien wie Festplatten umgesetzt wird.

## 4. Was ist der Unterschied zwischen einer Entität, einem Entitätstyp und einem Attribut? Kannst du mir das anhand einer Studentendatenbank erklären?

*stoff · Fundstelle richtig · Ähnlichkeit 0.898 · Claude*

Die Vorlesungsausschnitte erklären alle drei Begriffe, und die Studentendatenbank lässt sich daran gut veranschaulichen.

**Entitätstyp (Entitätsklasse):** Ein Entitätstyp entspricht einer Klasse von individuell identifizierbaren Objekten, also einer Tabelle. [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4] In der Studentendatenbank ist „Student“ der Entitätstyp.

**Entität (Tupel, Datensatz):** Eine Entität ist ein konkretes Objekt dieser Klasse, also eine einzelne Tabellenzeile. [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4] Zum Beispiel ist der Studierende „Fichte“ mit der Matrikelnummer 26120 eine Entität. [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19]

**Attribut:** Ein Attribut ist eine Eigenschaft einer Entität und entspricht einer Tabellenspalte. [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7] Bei den Studierenden sind das Matrikelnummer und Name. [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19]

**Kurz zusammengefasst:** Student (Entitätstyp) ist die Tabelle, Fichte (Entität) ist eine Zeile darin, und Name (Attribut) ist eine Spalte darin.

## 5. Wie unterscheiden sich das konzeptuelle, das logische und das physische Datenbankschema voneinander?

*stoff · Fundstelle richtig · Ähnlichkeit 0.886 · Claude*

Das konzeptuelle, das logische und das physische Datenbankschema unterscheiden sich in ihrem Abstraktionsgrad und in dem, was sie festlegen:

- **Konzeptuelles Schema (Semantisches Datenmodell, SDM):** Es entsteht im fachlichen Entwurf. Relevante Objekte der realen Welt, ihre Eigenschaften und Beziehungen werden erhoben und grafisch sowie textuell beschrieben, z. B. als ERD [Grundlegende Definitionen, 00:09:50 - 00:10:27, Folie 11]. Es ist unabhängig von jeder Technik.

- **Logisches Schema:** Das konzeptuelle Modell wird um datentechnische Angaben wie Feldformate, Feldlängen, Datentypen und Speicherung erweitert. Es muss den Regeln des gewählten Datenmodells folgen, meist dem relationalen Modell mit Tabellen, Spalten und Schlüsseln [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12]. Diese Phase wird auch Designphase genannt.

- **Physisches Schema:** Das logische Modell wird in der Syntax des konkreten DBMS formuliert, etwa in SQL. Das Ergebnis ist das physische Datenbankschema, mit dem die Datenbank tatsächlich erzeugt und befüllt werden kann [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12]. Zusätzlich gehören dazu Maßnahmen wie Zugriffsoptimierung (Indexe) und Datensicherheit [Grundlegende Definitionen, 00:12:15 - 00:13:17, Folie 14].

**Kurz zusammengefasst:** Vom konzeptuellen über das logische zum physischen Schema wird die Beschreibung immer konkreter: von der fachlichen Sicht über die Datenmodellsicht bis zur systemspezifischen Umsetzung.

## 6. Warum haben Datenmodelle meistens eine längere Lebensdauer als die Software, die darauf zugreift?

*stoff · Fundstelle richtig · Ähnlichkeit 0.897 · Claude*

Datenmodelle haben in der Regel eine wesentlich längere Lebensdauer als Funktionen, Prozesse und die zugehörige Software. Der Grund: Daten bleiben auch dann erhalten und werden weiter genutzt, wenn die Software ersetzt wird. Deshalb sollten Daten grundsätzlich allen Anwendungen zur Verfügung stehen, die sie benötigen, und nicht nur einer bestimmten IT-Anwendung gehören. Man sagt daher: „Daten sind stabil, Funktionen sind es nicht.“ [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10]

## 7. Was ist der Unterschied zwischen Selektion und Projektion in der Relationenalgebra?

*stoff · Fundstelle richtig · Ähnlichkeit 0.903 · Claude*

Die Vorlesung zur Relationenalgebra erklärt die beiden Operationen wie folgt:

- **Projektion**: Man wählt nur bestimmte **Spalten** einer Tabelle aus [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].
- **Selektion**: Man wählt bestimmte **Zeilen** aus, die einem Kriterium entsprechen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

Der Unterschied liegt also darin, ob man Attribute (Spalten) oder Tupel (Zeilen) herausfiltert.

## 8. Wie hängen SQL und die CRUD-Operationen zusammen? Welche SQL-Befehle entsprechen den einzelnen Operationen?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.897 · Claude*

Die CRUD-Operationen (Create, Read, Update, Delete) sind die vier Grundfunktionen persistenter Speicher [Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17]. SQL ist die Datenbanksprache, mit der sich genau diese Operationen in relationalen Datenbanken umsetzen lassen: Sie dient zur Definition von Datenstrukturen sowie zum Einfügen, Verändern, Löschen und Abfragen von Datenbeständen [Grundlegende Definitionen, 00:13:17 - 00:13:44, Folie 15].

Die Zuordnung zu den SQL-Befehlen wird in den Ausschnitten nicht ausdrücklich genannt. Sie ergibt sich aber aus den dort beschriebenen Funktionen von SQL:

- **Create** entspricht dem Einfügen neuer Datensätze, also `INSERT`.
- **Read** entspricht dem Abfragen bzw. Auslesen von Daten, also `SELECT`.
- **Update** entspricht dem Verändern bestehender Datensätze, also `UPDATE`.
- **Delete** entspricht dem Löschen von Datensätzen, also `DELETE`.

Die Ausschnitte zeigen außerdem, wie der Weg einer solchen Operation verläuft: Sie startet in der Benutzungsoberfläche, durchläuft die logischen Ebenen der Anwendung und wird schließlich in der Persistenz-Schicht ausgeführt, wo der direkte Zugriff auf die Datenbank erfolgt [Grundlegende Definitionen, 00:14:55 - 00:15:36, Folie 18]. Die Persistenz-Schicht übersetzt dabei die objektorientierte Sicht der Anwendung in die relationale Darstellung der Daten [Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17].

Ein Hinweis zur Einordnung: Da SQL weitgehend standardisiert ist, aber in den Datenbanksystemen leicht unterschiedliche Dialekte verwendet werden, unterscheiden sich die Befehle im Detail je nach System [Grundlegende Definitionen, 00:13:44 - 00:14:19, Folie 16]. Die oben genannte Zuordnung gilt aber grundsätzlich für alle gängigen Systeme.

## 9. Wenn ich mein Datenbankmanagementsystem wechsle, muss ich dann mein komplettes Datenmodell neu erstellen?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.866 · Claude*

Die Vorlesungsausschnitte beantworten nur einen Teil dieser Frage: Sie sagen, dass Datenmodelle in der Regel eine wesentlich längere Lebensdauer haben als Software und dass Daten auch dann weiterhin genutzt werden, wenn Software ersetzt wird [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10]. Daraus lässt sich ableiten, dass ein Datenmodell nicht zwingend mit einem Software- oder Systemwechsel verworfen werden muss, da Daten stabil sind und allen Anwendungen zur Verfügung stehen sollten.

Ob und wie das Datenmodell bei einem Wechsel des DBMS konkret angepasst werden muss, wird in den Ausschnitten nicht behandelt. Dort steht lediglich, dass das DBMS das Datenbankmodell festlegt und maßgeblich über Funktionalität und Geschwindigkeit entscheidet [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5]. Welche Modelleigenschaften beim Wechsel erhalten bleiben oder angepasst werden müssen, geht aus den Ausschnitten nicht hervor.

## 10. Woher weiß ich bei der Erstellung eines ER-Diagramms, ob etwas ein eigener Entitätstyp oder nur ein Attribut sein sollte?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Die Vorlesungsausschnitte behandeln zwar, was Entitätstypen, Attribute und Beziehungen sind, enthalten aber keine Regel, wie man beim Entwurf entscheidet, ob ein Sachverhalt ein eigener Entitätstyp oder ein Attribut wird.

Immerhin lassen sich die Definitionen als Orientierung nutzen: Ein Entitätstyp steht für eine Klasse von individuell identifizierbaren Objekten, ein Attribut dagegen für eine Eigenschaft einer Entität [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4]. Ein Attribut ist also eine Eigenschaft, die im Kontext zu einer Entität steht, während ein Entitätstyp Objekte beschreibt, die selbst Eigenschaften haben und zueinander in Beziehung stehen können [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7].

Die Entscheidung, welche Seite eines Sachverhalts zutrifft, wird in den Ausschnitten aber nicht behandelt.

## 11. Warum braucht man bei einer N:M-Beziehung eigentlich eine zusätzliche Tabelle?

*stoff · Fundstelle richtig · Ähnlichkeit 0.863 · Claude*

Bei einer N:M-Beziehung kann jeder Datensatz in Tabelle R keinem, einem oder mehreren Datensätzen in Tabelle S zugeordnet sein und umgekehrt [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17]. Eine solche Zuordnung lässt sich in einer relationalen Datenbank nicht direkt abbilden: Ein Fremdschlüssel in einer der beiden Tabellen könnte nur auf einen einzigen Datensatz verweisen, bei vielen Zuordnungen wären also Mehrfachwerte nötig.

Deshalb wird eine separate Verbindungstabelle angelegt. Diese enthält die Primärschlüssel beider Tabellen jeweils als Fremdschlüssel, und deren Kombination bildet den zusammengesetzten Primärschlüssel [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14]. Die Verbindungstabelle kann außerdem beziehungsspezifische Attribute enthalten, etwa ein Anmeldedatum oder eine Rollenbezeichnung [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].

Technisch gesehen wird eine N:M-Beziehung damit durch zwei 1:N-Beziehungen dargestellt [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].

Die Vorlesungsausschnitte enthalten keine Angaben dazu, wie solche Verbindungstabellen in einem konkreten Datenbanksystem umgesetzt werden.

## 12. Was ist der Unterschied zwischen einem Primärschlüssel, einem Fremdschlüssel und einem Schlüsselkandidaten?

*stoff · Fundstelle richtig · Ähnlichkeit 0.904 · Claude*

Die Ausschnitte behandeln alle drei Begriffe, sodass die Frage vollständig beantwortet werden kann:

**Schlüsselkandidat:** Ein Attribut oder eine Attributkombination, die einen Datensatz eindeutig identifiziert. Eine Tabelle kann mehrere Schlüsselkandidaten haben, aus denen einer ausgewählt wird [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10].

**Primärschlüssel:** Der eine Schlüssel, auf den man sich festlegt. Er ist eine minimale Attributkombination, die jede Entität eindeutig identifiziert. In der Praxis wählt man häufig ein einfaches, oft künstliches Attribut wie eine Mitarbeiternummer oder eine ID [Datenmodellierung mit ERD, 00:03:53 - 00:04:32, Folie 6].

**Fremdschlüssel:** Ein Attribut in einer Tabelle, das auf den Primärschlüssel einer anderen Tabelle verweist. Bei einer 1:1-Beziehung übernimmt Tabelle S den Primärschlüssel aus R als Fremdschlüssel, der dort zugleich Primärschlüssel wird [Datenmodellierung mit ERD, 00:09:57 - 00:10:49, Folie 15]. Bei einer 1:N-Beziehung enthält die N-Seite den Fremdschlüssel, behält aber einen eigenen Primärschlüssel [Datenmodellierung mit ERD, 00:10:49 - 00:11:27, Folie 16].

**Kurz zusammengefasst:** Schlüsselkandidaten sind alle möglichen eindeutigen Identifikatoren einer Tabelle. Der Primärschlüssel ist der gewählte davon, und der Fremdschlüssel ist ein Verweis auf den Primärschlüssel einer anderen Tabelle.

## 13. Warum sollte man eine 1:1-Beziehung möglichst vermeiden und wann wäre sie trotzdem sinnvoll?

*stoff · Fundstelle richtig · Ähnlichkeit 0.861 · Claude*

Eine 1:1-Beziehung sollte man möglichst vermeiden, weil die Informationen, die so zueinander in Beziehung stehen, meist ohnehin in einer einzigen Tabelle Platz finden [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12]. Die Aufteilung auf zwei Tabellen bringt dann nur zusätzlichen Aufwand ohne Nutzen.

Sinnvoll ist eine 1:1-Beziehung in zwei Fällen:
- um eine Tabelle aufgrund ihrer Komplexität zu teilen [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12],
- um einen Teil der Daten aus Gründen der Zugriffsrechte, etwa des Datenschutzes, zu isolieren [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].

Der Sprecher nennt im Transkript zusätzlich Performance-Gründe für die Trennung [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].

## 14. Wie würde ich eine Datenbank modellieren, in der Studierende mehrere Vorlesungen besuchen und für jede Vorlesung eine individuelle Note erhalten?

*stoff · Fundstelle richtig · Ähnlichkeit 0.887 · Claude*

Die Vorlesungen behandeln die Modellierung einer Beziehung zwischen Studierenden und Vorlesungen als N-zu-M-Beziehung, die durch eine eigenständige Relationstabelle umgesetzt wird. Die Entität Student hat dabei die Matrikelnummer als Primärschlüssel und den Namen, die Entität Vorlesung die Vorlesungsnummer als Primärschlüssel und den Titel [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19]. Die Beziehung „hört“ wird in einer eigenen Tabelle mit den Attributen Matrikelnummer und Vorlesungsnummer abgebildet, etwa so, dass Student 26120 die Vorlesungen 5001 und 5045 hört [Datenmodellierung mit ERD, 00:14:25 - 00:15:35, Folie 19] [Datenmodellierung mit ERD, 00:15:35 - 00:16:24, Folie 19].

Wie man dort zusätzlich eine Note pro Vorlesung speichert, wird in den Ausschnitten nicht behandelt. Nach dem Muster der Vorlesung ließe sich das Attribut Note jedoch sinnvoll in die Relationstabelle „hört“ aufnehmen, da es sowohl vom Studierenden als auch von der Vorlesung abhängt.

Dazu, wie die Vorlesungen die Konzepte Entitätstyp, Beziehung und Attribut in der Chen-Notation erklären, siehe [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4].

## 15. Was ist ein schwacher Entitätstyp und warum kann dieser nicht unabhängig von einem starken Entitätstyp existieren?

*stoff · Fundstelle richtig · Ähnlichkeit 0.917 · Claude*

Ein schwacher Entitätstyp kann nicht allein durch seine eigenen Attribute identifiziert werden. Deshalb benötigt er einen Fremdschlüssel, der auf den Primärschlüssel des starken Entitätstyps verweist. Gemeinsam mit seinen restlichen Attributen bildet dieser Fremdschlüssel den Primärschlüssel des schwachen Entitätstyps [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20]. Im ERD erkennt man ihn an der doppelten Umrahmung [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

Er kann nicht unabhängig existieren, weil er logisch und funktional an den starken Entitätstyp gebunden ist, von dem er strukturell abhängt. Der starke Entitätstyp ist ihm übergeordnet [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

Zur Veranschaulichung lässt sich dieser Zusammenhang mit der Komposition aus der Objektorientierung vergleichen, bei der ein Teil nur gemeinsam mit seinem Ganzen bestehen kann. Ebenso ähnelt er einer Vererbungshierarchie, in der die Unterklasse ohne die Oberklasse keinen Sinn ergibt [Datenmodellierung mit ERD, 00:17:35 - 00:17:55, Folie 20].

## 16. Was passiert mit den Bestellungen eines Kunden, wenn ich den Kunden aus der Datenbank lösche? Welche Möglichkeiten habe ich dabei?

*stoff · Fundstelle richtig · Ähnlichkeit 0.855 · Claude*

Die Frage lässt sich nur teilweise beantworten. Die Ausschnitte behandeln zwar das Löschverhalten bei Fremdschlüsseln, aber nicht konkret Bestellungen.

**Möglichkeiten beim Löschen:** Über ON DELETE legt man fest, was passiert, wenn ein Eintrag in der Elterntabelle gelöscht wird, auf den sich Fremdschlüssel in der Kindtabelle beziehen [Datenmodellierung mit ERD, 00:23:06 - 00:23:58, Folie 28]. Dafür stehen die Aktionen CASCADE, SET NULL, NO ACTION und RESTRICT zur Verfügung [Datenmodellierung mit ERD, 00:23:06 - 00:23:58, Folie 28]. Die Ausschnitte nennen diese Aktionen nur auf, erklären sie aber nicht im Einzelnen.

**Beispiel aus der Bankdatenbank:** Dort wird das Löschverhalten im Zusammenhang mit Kunden erläutert. Wird ein Kunde gelöscht, müssen auch die zugehörigen Konten bzw. Depots gelöscht werden [Datenmodellierung mit UML, 00:01:58 - 00:02:26, Folie 6]. Das entspricht dem Prinzip einer Kaskadierung.

**Nicht behandelt:** Welche konkrete Aktion für Bestellungen sinnvoll ist, also ob man sie mitlöschen, auf NULL setzen oder das Löschen des Kunden verhindern sollte, wird in den Ausschnitten nicht behandelt.

## 17. Kann eine Tabelle gleichzeitig mehrere Fremdschlüssel besitzen, die auf dieselbe Tabelle verweisen? Wie würde man beispielsweise eine Vorgesetztenbeziehung modellieren?

*stoff · Fundstelle richtig · Ähnlichkeit 0.899 · Claude*

Ja, eine Tabelle kann mehrere Fremdschlüssel besitzen, die auf dieselbe Tabelle verweisen. Das ist typisch für reflexive Beziehungen.

Bei einer reflexiven N:M-Beziehung innerhalb einer Tabelle wird eine eigene Verknüpfungstabelle benötigt, die zwei Fremdschlüssel enthält, beide mit Verweis auf dieselbe Tabelle [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

Für eine Vorgesetztenbeziehung bedeutet das konkret:
- Die Personaltabelle enthält die Mitarbeitenden mit Personalnummer, Vorname und Nachname [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].
- Eine separate Tabelle `IstChefVon` enthält die beiden Spalten `Vorgesetzter` und `Untergebener`. Beide sind Fremdschlüssel auf die Spalte Personalnummer der Personaltabelle [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].
- Die Kombination aus `Vorgesetzter` und `Untergebener` bildet den zusammengesetzten Primärschlüssel dieser Tabelle [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

Begründung: Eine Person kann mehrere Untergebene haben und ein Untergebener kann unter Umständen mehrere Vorgesetzte haben. Daher handelt es sich um eine N:M-Beziehung, die nur über eine Verknüpfungstabelle abgebildet werden kann [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].

Die Vorlesungsausschnitte gehen nicht darauf ein, wie sich die Rollenbezeichnung oder Hierarchieebenen einer Vorgesetztenbeziehung über die reine Verknüpfung hinaus modellieren lassen.

## 18. Was unterscheidet die Chen-Notation von der Krähenfußnotation und kann man mit beiden dieselben Sachverhalte darstellen?

*stoff · Fundstelle richtig · Ähnlichkeit 0.869 · Claude*

Die Chen-Notation und die Krähenfuß-Notation unterscheiden sich vor allem in der grafischen Darstellung der Kardinalitäten:

- **Chen-Notation:** Entitäten sind Rechtecke, Beziehungen sind Rauten. Die Kardinalitäten (z. B. 1 und N) werden direkt an die Verbindungslinien geschrieben [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23].
- **Krähenfuß-Notation (Martin):** Kardinalitäten werden über Symbole an den Linienenden dargestellt: ein Kreis für „optional“, ein senkrechter Strich für „genau 1“ und ein Krähenfuß für „viele“ [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23].

Ja, mit beiden Notationen lassen sich dieselben Sachverhalte darstellen. Entitäten, Beziehungen und Kardinalitäten finden sich in allen Notationen wieder, nur in unterschiedlicher grafischer Form [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23]. Das Beispiel „Mitarbeiter leitet Projekt“ mit einer 1:N-Beziehung kann also in beiden Notationen gleichwertig modelliert werden [Datenmodellierung mit ERD, 00:02:39 - 00:03:53, Folie 5].

## 19. Warum muss man Datenbanken überhaupt normalisieren? Was wäre so schlimm daran, alles in einer großen Tabelle zu speichern?

*stoff · Fundstelle richtig · Ähnlichkeit 0.890 · Claude*

Die Vorlesungsausschnitte zur Normalisierung beantworten die Frage teilweise: Warum man normalisiert, aber nicht ausdrücklich, was an einer großen Tabelle konkret schlecht wäre.

Normalisierung dient dazu, Attribute auf mehrere logisch getrennte Relationen aufzuteilen, und ihr Ziel ist eine Struktur ohne vermeidbare Redundanzen [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2]. Redundante Daten führen dazu, dass Änderungen nicht konsistent durchgeführt werden: Wenn etwa die Adresse eines Kunden in mehreren Datensätzen gespeichert ist, müssen alle Vorkommen angepasst werden, und bleibt das unvollständig, entstehen veraltete oder widersprüchliche Informationen, sogenannte Datenbank-Anomalien. Außerdem belegt die mehrfache Speicherung derselben Daten unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Die Normalisierung hat also vor allem den Zweck, redundante Speicherung und die daraus folgenden Anomalien zu vermeiden [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23].

Der Nachteil der Normalisierung wird ebenfalls genannt: Sie führt zu mehr Tabellen, die über Primär- und Fremdschlüssel verbunden sind, wodurch Abfragen komplexer werden [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23]. Ob dieser Effekt für Suchanfragen gravierend ist, wird im Vortrag als Frage aufgeworfen, aber nicht abschließend beantwortet. Die dritte Normalform gilt dabei als guter Kompromiss zwischen Konsistenz und Effizienz [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23].

Was genau bei einer einzigen großen Tabelle konkret schiefgeht, etwa welche Abhängigkeiten dafür verantwortlich sind, wird in den vorliegenden Ausschnitten nicht behandelt.

## 20. Kannst du mir den Unterschied zwischen der ersten, zweiten und dritten Normalform anhand eines einfachen Beispiels erklären?

*stoff · Fundstelle richtig · Ähnlichkeit 0.865 · Claude*

Die drei Normalformen bauen aufeinander auf:

**1NF:** Alle Attributwerte sind atomar, es gibt also keine Listen oder Wiederholungsgruppen in einer Zelle. Dazu habe ich in den Ausschnitten keine genaue Fundstelle mit Beispiel gefunden; die 1NF wird nur als Voraussetzung der 2NF erwähnt [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9].

**2NF:** Ein Relationstyp ist in der 2NF, wenn er in der 1NF ist und jedes Nichtschlüsselattribut vom *vollen* Primärschlüssel abhängt, nicht nur von einem Teil davon [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Bei einem zusammengesetzten Schlüssel wäre z. B. eine Spalte, die nur von einer der beiden Schlüsselspalten abhängt, eine partielle Abhängigkeit und verletzt die 2NF.

**3NF:** Ein Relationstyp ist in der 3NF, wenn er in der 2NF ist und kein Nichtschlüsselattribut transitiv von einem anderen Nichtschlüsselattribut abhängt [Normalisierung und Normalformen, 00:10:08 - 00:10:43, Folie 17]. Ein Beispiel aus den Vorlesungen: In einer Kundentabelle hängt die Frage, ob ein Name oder ein Firmenname eingetragen wird, vom Kundentyp ab und nicht direkt von der Kundennummer. Diese transitive Abhängigkeit verletzt die 3NF [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18].

Ein einfaches Beispiel zur Verdeutlichung: Eine Tabelle Bestellung(Bestellnr, Kundennr, Kundenort) mit Kundenort als Attribut ist in der 2NF, verletzt aber die 3NF, weil Kundenort von Kundennr und nicht direkt von Bestellnr abhängt. Auslagern in eine eigene Kundentabelle löst das. Dieses Beispiel ist eine eigene Ergänzung und nicht aus den Vorlesungsausschnitten.

## 21. Was bedeutet es, dass ein Attribut atomar sein muss? Darf ich mehrere Telefonnummern in einer einzigen Zelle speichern?

*stoff · Fundstelle richtig · Ähnlichkeit 0.859 · Claude*

**Atomar bedeutet:** Jeder Wert steht einzeln in einem Datenfeld. Laut Vorlesung gilt eine Tabelle in der Ersten Normalform (1NF), wenn alle Informationen atomar vorliegen, also jede Information eine eigene Spalte bekommt [Normalisierung und Normalformen, 00:03:09 - 00:03:36, Folie 6]. Keine Listen in einer Zelle und keine zusammengesetzten Felder: Eine Adresse wird z. B. in Straße, Hausnummer, Postleitzahl und Ort getrennt gespeichert [Normalisierung und Normalformen, 00:03:09 - 00:03:36, Folie 6].

**Zu Ihrer Frage:** Nein, mehrere Telefonnummern sollten nicht in einer einzigen Zelle gespeichert werden, da dies der 1NF widerspricht [Normalisierung und Normalformen, 00:03:09 - 00:03:36, Folie 6]. Stattdessen sollten Sie die Telefonnummern z. B. in einer eigenen Tabelle speichern, die über einen Fremdschlüssel mit der Personentabelle verbunden ist [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7]. Ob dies genau so in der Vorlesung als Lösung für Telefonnummern behandelt wird, geht aus den Ausschnitten nicht explizit hervor; die Lösung folgt aus den Definitionen zu Fremdschlüsseln und Beziehungen.

## 22. Was ist der Unterschied zwischen einer partiellen und einer transitiven Abhängigkeit?

*stoff · Fundstelle richtig · Ähnlichkeit 0.852 · Claude*

Die Ausschnitte behandeln transitive Abhängigkeiten, nicht ausdrücklich partielle Abhängigkeiten. Daher kann ich nur den Teil zur transitiven Abhängigkeit beantworten.

Eine transitive Abhängigkeit liegt vor, wenn ein Nichtschlüssel-Attribut nicht direkt vom Primärschlüssel abhängt, sondern über ein anderes Nichtschlüssel-Attribut. Im Beispiel "Kunde" ist das so: Ob ein Name oder Firmenname existiert, hängt vom Kundentyp ab und nicht vom Primärschlüssel Kundennummer [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18]. Dies verletzt die dritte Normalform. Die Lösung besteht darin, Privatkunde und Geschäftskunde in eigene Tabellen auszulagern, die über die Kundennummer verbunden sind [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19].

Zur partiellen Abhängigkeit, also einer Abhängigkeit eines Nichtschlüssel-Attributs von nur einem Teil eines zusammengesetzten Schlüssels, finden sich in den Ausschnitten keine Angaben.

## 23. Wenn meine Tabelle nur einen einfachen Primärschlüssel besitzt und bereits in der ersten Normalform ist, befindet sie sich dann automatisch in der zweiten Normalform?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Ja, das ist korrekt. Die 2NF verlangt, dass jedes Nichtschlüsselattribut vollständig vom gesamten Primärschlüssel abhängt, und eine partielle Abhängigkeit kann nur dann auftreten, wenn der Primärschlüssel aus mehreren Attributen besteht. Bei einem einfachen Primärschlüssel ist eine Tabelle, die bereits in der 1NF ist, daher automatisch auch in der 2NF [Normalisierung und Normalformen, 00:06:04 - 00:06:37, Folie 10] [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9].

Hinweis: Mit der 3NF ist das nicht gleichbedeutend. Eine Tabelle in der 2NF kann noch transitive Abhängigkeiten zwischen Nichtschlüsselattributen enthalten, die erst in der 3NF aufgelöst werden [Normalisierung und Normalformen, 00:10:08 - 00:10:43, Folie 17].

## 24. Welche konkreten Probleme können entstehen, wenn die Adresse eines Kunden bei jeder seiner Bestellungen erneut gespeichert wird?

*stoff · Fundstelle richtig · Ähnlichkeit 0.862 · Claude*

Wenn die Adresse eines Kunden bei jeder Bestellung erneut gespeichert wird, entstehen vor allem Redundanzen und daraus folgende Datenbank-Anomalien. Die Vorlesung nennt dazu: Ändert sich die Adresse, müssten alle Vorkommen manuell angepasst werden; geschieht das nicht vollständig, werden die Daten inkonsistent, teilweise veraltet oder widersprüchlich [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2]. Zudem belegt die mehrfache Speicherung derselben Daten unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Außerdem verletzt die wiederholte Adressspeicherung die dritte Normalform, weil die Adressdaten nicht direkt vom Primärschlüssel abhängen, sondern ein eigenes Datenobjekt bilden und mehrfach auftreten [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20]. Als Lösung wird eine zentrale Adress-Tabelle empfohlen, auf die Kunden nur über eine Adress-ID verweisen. So wird jede Adresse nur einmal gespeichert [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

Zu einzelnen Details, etwa wie eine Adressänderung bei bestehenden Bestellungen genau behandelt werden soll, habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind die transitiven Abhängigkeiten und die Aufteilung in Tabellen wie Kunde, Privatkunde und Geschäftskunde [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19].

## 25. Wenn ich alle Tabellen normalisiere und dadurch immer mehr Tabellen entstehen, wird meine Datenbank dann nicht irgendwann langsamer?

*stoff · Fundstelle richtig · Ähnlichkeit 0.884 · Claude*

Die Frage ist nur teilweise beantwortet: Die Ausschnitte sagen, dass Normalisierung zu mehr Tabellen führt, die über Primär- und Fremdschlüssel verbunden sind, und dass dies Suchanfragen komplexer macht [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23]. Eine Verlangsamung wird dabei nicht ausdrücklich bestätigt, nur angedeutet.

Laut Vorlesung ist die dritte Normalform ein guter Kompromiss: Sie gewährleistet Konsistenz und Effizienz, ohne die Performance unnötig zu belasten, und ist für die meisten Anwendungen ausreichend [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23]. Man muss also nicht zwingend immer weiter normalisieren.

Nicht behandelt wird in den Vorlesungen, wie stark sich die Abfragen konkret verlangsamen, und ob oder wie man dem etwa durch gezielte Denormalisierung entgegenwirkt.

## 26. In der Vorlesung wurde erwähnt, dass man die zweite Normalform teilweise schon durch die Erstellung eines ER-Diagramms erreicht. Bedeutet das, dass ein gutes ER-Diagramm die Normalisierung überflüssig macht?

*stoff · Fundstelle richtig · Ähnlichkeit 0.886 · Claude*

Nein, so ist es nicht gemeint. Die Vorlesung sagt lediglich, dass die 2NF "meistens schon indirekt erreicht" wird, wenn ein ER-Diagramm erstellt wird [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Das ist eine Erfahrungsaussage und kein Ersatz für die Prüfung.

Zur Einordnung: Die 2NF verlangt, dass jedes Nicht-Schlüssel-Attribut vollständig vom gesamten Primärschlüssel abhängt. Bei einem zusammengesetzten Primärschlüssel sind partielle Abhängigkeiten verboten, also Abhängigkeiten von nur einem Teil des Schlüssels [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Ein sorgfältig modelliertes ER-Diagramm vermeidet solche Fälle oft von selbst, weil Attribute dort meist dem Entitätstyp zugeordnet werden, zu dem sie tatsächlich gehören.

Die Vorlesung betont aber auch, dass gute Entwickler für die 2NF kein Modell auf dem Papier brauchen, sondern Geschäftsprozesse direkt mit dem Kunden klären können [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Das bedeutet nicht, dass die Normalisierung entfällt, sondern dass erfahrene Entwickler sie oft implizit einhalten.

Zu den weiteren Normalformen (3NF usw.) und dem Vorgehen bei der Normalisierung enthalten die vorliegenden Ausschnitte keine Angaben. Dazu kann ich aus diesen Ausschnitten nichts Verlässliches sagen.

## 27. Gibt es Situationen, in denen es sinnvoll ist, bewusst gegen eine Normalform zu verstoßen, beispielsweise bei einem Data Warehouse?

*teilweise · Fundstelle fehlt/falsch · Ähnlichkeit 0.854 · Claude*

Ja, die Vorlesungsausschnitte nennen dazu einen Hinweis, aber nicht den Fall Data Warehouse selbst.

Die Ausschnitte behandeln die Normalisierung im relationalen Datenbankdesign: Die nullte Normalform ist eine unnormalisierte Tabelle, in der alle Datenelemente zusammengefasst sind, und sie muss Schritt für Schritt normalisiert werden [Normalisierung und Normalformen, 00:01:50 - 00:02:20, Folie 4]. Die Einführung einer zentralen Adress-Tabelle vermeidet doppelte Daten und erfüllt die Anforderung, dass alle Informationen direkt vom Primärschlüssel abhängen [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

Zu der Frage, ob und wann man bewusst gegen eine Normalform verstößt, etwa in einem Data Warehouse, steht in den Ausschnitten nichts. Dazu habe ich in den Vorlesungen nichts gefunden. Die Ausschnitte behandeln außerdem keine Data Warehouses oder Denormalisierung als Entwurfsentscheidung.

## 28. Warum verwendet man bei der Datenmodellierung UML-Klassendiagramme, obwohl UML eigentlich auch zur Softwaremodellierung gedacht ist?

*stoff · Fundstelle richtig · Ähnlichkeit 0.894 · Claude*

Die Ausschnitte erklären nicht ausdrücklich, warum UML-Klassendiagramme trotz ihrer Herkunft als Softwaremodellierungssprache gewählt werden. Sie zeigen aber Gründe, die dafür sprechen: UML-Klassendiagramme gelten heute als Standard zur Modellierung von Datenstrukturen und werden in ISO-Normen als zeitgemäßer Ersatz für klassische ER-Diagramme empfohlen [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22].

Für die Datenmodellierung wird das Klassendiagramm außerdem auf Attribute und Beziehungen reduziert, Operationen und Methoden sind dabei unbedeutend [Datenmodellierung mit UML, 00:00:00 - 00:00:53, Folie 2]. Die Attribute werden mit Java-Datentypen versehen, was die spätere Umsetzung in Java oder relationalen Datenbanken erleichtert [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3]. Zudem legen Multiplizitäten fest, wie viele Objekte miteinander verknüpft sein können oder müssen [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4].

Welche Vorteile UML gegenüber anderen Notationen wie der Chen- oder Krähenfuß-Notation genau bietet, wird in den Ausschnitten nicht weiter erläutert.

## 29. Was ist der Unterschied zwischen einer Assoziation, einer Aggregation und einer Komposition?

*stoff · Fundstelle richtig · Ähnlichkeit 0.890 · Claude*

Eine **Assoziation** ist die allgemeine Beziehung zwischen zwei Klassen. Sie beschreibt nur, dass Objekte miteinander in Verbindung stehen, und kann navigierbar sein, wobei die Richtung über Pfeile festgelegt wird [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Hat die Verbindung selbst Eigenschaften, wird sie als Assoziationsklasse modelliert [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

Eine **Aggregation** ist eine Teil-Ganzes-Beziehung, bei der das Teil auch ohne das Ganze existieren kann. Beispiele sind Dreieck und Punkt oder Auto und Rad, denn ein Rad kann auch einzeln gelagert sein [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14; 00:07:10 - 00:07:28, Folie 15].

Eine **Komposition** ist eine stärkere Teil-Ganzes-Beziehung: Das Teil kann nicht ohne sein Ganzes existieren. Wird das Ganze gelöscht, wird auch das Teil gelöscht. Beispiele sind Haus und Raum sowie Verzeichnis und Datei [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14; 00:07:28 - 00:07:56, Folie 16].

**Kurz gesagt:** Eine Assoziation ist eine allgemeine Verbindung. Die Aggregation ist eine lockere Teil-Ganzes-Beziehung, bei der das Teil unabhängig existieren kann. Die Komposition ist eine enge Teil-Ganzes-Beziehung, bei der das Teil vom Ganzen abhängig ist.

## 30. Ich verstehe die Multiplizitäten nicht ganz. Was ist der Unterschied zwischen 0..*, 1..* und 0..1?

*stoff · Fundstelle richtig · Ähnlichkeit 0.873 · Claude*

Die Multiplizitäten geben an, wie viele Objekte einer Klasse mit einem Objekt der anderen Klasse in Beziehung stehen können oder müssen.

- **0..\*** (Kann-Assoziation, beliebig viele): Ein Objekt kann mit beliebig vielen Objekten in Beziehung stehen, muss aber nicht. Es ist also auch null Beziehungen möglich. [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4]
- **1..\*** (Muss-Assoziation, mindestens eins): Ein Objekt muss mit mindestens einem und beliebig vielen anderen Objekten in Beziehung stehen. Null Beziehungen sind nicht erlaubt. [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4]
- **0..1** (Kann-Assoziation, höchstens eins): Ein Objekt kann mit höchstens einem anderen Objekt in Beziehung stehen, muss aber nicht.

Ein Beispiel aus dem Simultan-Schach: Ein Spieler spielt zwischen 1 und 8 Partien gleichzeitig, also mindestens eine und höchstens acht. Jede Partie besteht aus genau zwei Spielern. [Datenmodellierung mit UML, 00:01:41 - 00:01:58, Folie 5]

Zu den Ausschnitten über Mengen und Zahlen in der Mathematik-Vorlesung finde ich dagegen nichts zu Multiplizitäten in UML-Klassendiagrammen.

## 31. Was bedeutet die Navigierbarkeit einer Assoziation und welchen Einfluss hat sie auf die spätere Implementierung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.888 · Claude*

Die Navigierbarkeit einer Assoziation legt fest, in welche Richtung eine Beziehung durchlaufen werden kann: Ein Objekt von A kann auf Objekte von B zugreifen, aber nicht notwendigerweise umgekehrt [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Ist die Assoziation bidirektional, können beide Seiten zugreifen. Ist sie nicht spezifiziert, trifft das Diagramm keine Aussage über die Richtung [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].

Für die Implementierung hat das folgende Konsequenzen:

- Jeder Zugriff erfolgt über einen Methodenaufruf, daher muss ein A-Objekt eine Referenz auf ein B-Objekt besitzen [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].
- Die Referenz muss nicht zwingend belegt sein, sie kann auch null sein [Datenmodellierung mit UML, 00:03:20 - 00:04:00, Folie 8].
- Eine Referenz in der einen Richtung ermöglicht keinen Zugriff in der anderen Richtung. Für eine bidirektionale Assoziation braucht man daher Referenzen in beide Klassen [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].

Zur Frage, wie sich die Navigierbarkeit konkret in Code-Attributen und Methoden niederschlägt, enthalten die Ausschnitte keine Angaben.

## 32. Wann benötigt man eine Assoziationsklasse anstelle einer gewöhnlichen Assoziation?

*stoff · Fundstelle richtig · Ähnlichkeit 0.870 · Claude*

Eine Assoziationsklasse benötigt man dann, wenn die Verbindung selbst eigene Attribute besitzt, also Informationen, die weder zur einen noch zur anderen Klasse gehören. [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9] Das Beispiel dafür ist ein Lieferant, der ein Produkt mit einem mengenabhängigen individuellen Rabatt liefert: Der Rabatt gehört weder zum Lieferanten noch zum Produkt, sondern zur Verbindung zwischen beiden. Deshalb wird er in einer eigenen Klasse hinterlegt, die Lieferant und Produkt verbindet. [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9]

Eine gewöhnliche Assoziation sagt dagegen nur, dass ein Objekt andere Objekte kennen kann, also eine reine „kennt“-Beziehung ohne eigene Daten. [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4]

## 33. Wie würde man einen Kunden modellieren, der entweder Privatkunde oder Geschäftskunde sein kann? Wäre hier eine Vererbung sinnvoll?

*stoff · Fundstelle richtig · Ähnlichkeit 0.866 · Claude*

Ja, die Vorlesungsausschnitte beantworten die Frage zum Teil.

**Modellierung über Spezialisierung/Vererbung:** Die Vorlesung zeigt Vererbung anhand eines Oberbegriffs, der immer weiter spezifiziert wird, etwa Person mit den Unterklassen Kunde, Mitarbeiter, Student oder Lieferant [Datenmodellierung mit UML, 00:05:18 - 00:05:45, Folie 12]. Übertragen auf die Frage bietet sich also ein allgemeiner Kunde als Oberklasse an, von dem Privatkunde und Geschäftskunde abgeleitet werden.

**Umsetzung im relationalen Schema:** Bei der Normalisierung wird vorgeschlagen, die allgemeine Tabelle Kunde mit Kundennummer und Adresse beizubehalten und die spezialisierten Daten in die Tabellen Privatkunde (Vorname, Nachname) und Geschäftskunde (Firmenname) auszulagern, jeweils verbunden über die Kundennummer. Dadurch hängt jedes Attribut direkt vom Primärschlüssel ab und es entstehen keine transitiven Abhängigkeiten [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19].

**Nicht behandelt:** Die Ausschnitte erklären nicht ausdrücklich, wie man festlegt, dass ein Kunde genau eine der beiden Rollen hat, oder wie diese Einschränkung in UML (z. B. als Disjunktheit) dargestellt wird.

## 34. Wie lässt sich eine Komposition aus einem UML-Klassendiagramm mithilfe von Fremdschlüsseln und Löschregeln in einer relationalen Datenbank umsetzen?

*teilweise · Fundstelle fehlt/falsch · Ähnlichkeit 0.872 · Claude*

Die Vorlesungsausschnitte behandeln Assoziationen, Multiplizitäten und die Umsetzung von N:M-Beziehungen über Verbindungstabellen mit Fremdschlüsseln. Zur Komposition selbst, also der Übersetzung einer UML-Komposition in Fremdschlüssel und Löschregeln (z. B. ON DELETE CASCADE), finde ich in den Ausschnitten nichts.

Verwandt ist die Umsetzung von Beziehungen über Fremdschlüssel: Bei einer N:M-Beziehung enthält eine separate Relation die Primärschlüssel beider Tabellen als Fremdschlüssel, und beide zusammen bilden deren Primärschlüssel [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17]. Die Verbindungstabelle kann zudem weitere beziehungsspezifische Attribute enthalten [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17]. Im Klassendiagramm legen Multiplizitäten fest, wie viele Objekte miteinander verknüpft sein können oder müssen [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4].

Ob und wie eine Komposition darüber hinaus umgesetzt wird, wird in den Ausschnitten nicht behandelt.

## 35. Kann man jede Vererbung aus einem UML-Klassendiagramm auch in einem relationalen Datenbankmodell abbilden?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.881 · Claude*

Ja, prinzipiell lässt sich Vererbung aus einem UML-Klassendiagramm auf ein relationales Modell abbilden. Die Vorlesungsausschnitte beschreiben die Vererbung nur konzeptionell: Die Oberklasse enthält die gemeinsamen Merkmale, die Unterklassen verfeinern oder ergänzen sie, und ein Objekt der Unterklasse „ist ein“ Objekt der Oberklasse [Datenmodellierung mit UML, 00:04:50 - 00:05:18, Folie 11]. Die UML-Notation dafür ist ein Pfeil mit weißer Spitze von der Unterklasse zur Oberklasse [Datenmodellierung mit UML, 00:04:50 - 00:05:18, Folie 11].

Welche konkreten Abbildungsstrategien (etwa eine Tabelle pro Klasse, eine gemeinsame Tabelle oder eine Tabelle pro Unterklasse) verwendet werden, wird in den vorliegenden Ausschnitten nicht behandelt. Dazu habe ich in den Vorlesungen keine Fundstelle gefunden.

## 36. Wann sollte ich lieber ein ER-Diagramm und wann ein UML-Klassendiagramm zur Datenmodellierung verwenden?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.902 · Claude*

Die Ausschnitte enthalten keine direkte Empfehlung, wann man welches Diagramm wählen sollte. Sie beschreiben aber die Unterschiede und Einsatzgebiete beider Ansätze:

- Das ER-Modell beschreibt einen fachlich-sachlichen Ausschnitt der realen Welt und dient in der konzeptionellen Phase der Verständigung zwischen Anwendern und Entwicklern. Später ist es Grundlage für das Design relationaler Datenbanken [Datenmodellierung mit ERD, 00:00:00 - 00:00:57, Folie 2].
- UML-Klassendiagramme gelten heute als Standard zur Modellierung von Datenstrukturen und werden in ISO-Normen als zeitgemäßer Ersatz für klassische ER-Diagramme empfohlen [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22].
- Von der Ausdrucksstärke her sind beide vergleichbar. Das ER-Modell stellt nur die Daten dar, UML-Klassendiagramme können zusätzlich Operationen bzw. Methoden abbilden [Datenmodellierung mit ERD, 00:00:57 - 00:01:46, Folie 3]. In der UML-Vorlesung werden Operationen für die Datenmodellierung allerdings als unbedeutend bezeichnet [Datenmodellierung mit UML, 00:00:00 - 00:00:53, Folie 2].
- UML-Klassendiagramme eignen sich gut, wenn die Attribute direkt mit Java-Datentypen wie String, Date oder BigDecimal typisiert werden sollen, da dies die spätere Umsetzung in Java oder relationale Datenbanken erleichtert [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

Welche Notation konkret gewählt werden sollte, geht aus den Ausschnitten nicht hervor.

## 37. Wie funktioniert eine Vektordatenbank und warum wird sie bei RAG-Systemen in Verbindung mit Large Language Models eingesetzt?

*fremd · richtig abgelehnt · Ähnlichkeit 0.849 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind relationale Datenbanksysteme, SQL und der interne Aufbau eines Datenbankmanagementsystems (DBMS) mit Transaktions- und Lock-Manager.

## 38. Wie funktioniert der CAP-Satz bei verteilten Datenbanksystemen und warum kann man bei einer Netzwerkpartition nicht gleichzeitig vollständige Konsistenz und Verfügbarkeit garantieren?

*fremd · richtig abgelehnt · Ähnlichkeit 0.853 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Die Ausschnitte behandeln Datenbankarchitektur (Transaktions- und Lock-Manager, Recovery-Manager), Normalisierung sowie Mengenlehre (Vereinigung, Schnitt, Komplement). Verwandt ist allenfalls der Recovery-Manager [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6], der nach einem Fehler wieder einen korrekten Zustand herstellt, sowie die Transaktionsüberwachung, die Befehle vollständig oder gar nicht ausführt. Zum CAP-Satz selbst enthalten die Ausschnitte keine Aussagen.

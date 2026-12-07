# Antworten auf die Testfragen (testfragen_extern.csv)

## 1. Was ist eigentlich der Unterschied zwischen einer Datenbank, einem Datenbankmanagementsystem und einem Datenbanksystem?

*stoff · Fundstelle richtig · Ähnlichkeit 0.919 · Claude*

Laut den Vorlesungen besteht ein Datenbanksystem (DBS) aus zwei Teilen: dem Datenbankmanagementsystem (DBMS) und der Datenbank (DB).

- **Datenbank (DB):** Die Menge der zu verwaltenden Daten selbst, auch „Datenbasis“ genannt [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].
- **Datenbankmanagementsystem (DBMS):** Die Verwaltungssoftware. Es organisiert die strukturierte Speicherung der Daten, kontrolliert alle lesenden und schreibenden Zugriffe und legt das Datenbankmodell fest. Es vermittelt zwischen der Datenbasis und den Programmen oder Benutzenden [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5; Grundlegende Definitionen, 00:01:15 - 00:01:39, Folie 3].
- **Datenbanksystem (DBS):** Das Gesamtsystem zur elektronischen Datenverwaltung, also DBMS und DB zusammen. Seine Aufgabe ist es, große Datenmengen effizient, konsistent und dauerhaft zu speichern und benötigte Teilmengen bedarfsgerecht bereitzustellen [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].

Kurz gesagt: Die Datenbank sind die Daten, das DBMS ist die Software, die sie verwaltet, und das Datenbanksystem ist das Ganze aus beidem.

## 2. Warum sollte ich eine relationale Datenbank verwenden, wenn ich meine Daten auch einfach in einer Excel-Tabelle speichern kann?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.881 · Claude*

Die Ausschnitte beantworten nur einen Teil dieser Frage. Sie erklären, wie eine relationale Datenbank aufgebaut ist: Daten liegen in Tabellen (Relationen), Zeilen sind Tupel, Spalten sind Attribute, und Primär- und Fremdschlüssel verknüpfen Tabellen miteinander [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7]. Außerdem wird das DBMS als System beschrieben, das alle lesenden und schreibenden Zugriffe kontrolliert und maßgeblich über Funktionalität und Geschwindigkeit entscheidet [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].

Ein zentraler Vorteil wird ebenfalls genannt: Eine ungeeignete Tabellenstruktur mit Redundanzen führt dazu, dass Daten bei Änderungen nur teilweise angepasst werden, was zu widersprüchlichen Informationen (sogenannten Datenbank-Anomalien) und unnötigem Speicherplatzverbrauch führt. Durch Normalisierung lassen sich vermeidbare Redundanzen beseitigen [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Dazu habe ich in den Vorlesungen keinen direkten Vergleich zwischen relationalen Datenbanken und Excel-Tabellen gefunden. Auch Aspekte wie Mehrbenutzerzugriff, Datensicherheit oder die Möglichkeit, Daten mit Abfragen über die Relationenalgebra zu verknüpfen und zu filtern, werden in den Ausschnitten nur angedeutet bzw. nicht im Vergleich zu Tabellenkalkulationen behandelt [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

## 3. Was bedeutet es, wenn Daten persistent und konsistent gespeichert werden?

*stoff · Fundstelle richtig · Ähnlichkeit 0.847 · Claude*

Die Ausschnitte beantworten die Frage teilweise:

Ein Datenbanksystem hat die Aufgabe, Daten **widerspruchsfrei (konsistent)** und **dauerhaft (persistent)** zu speichern [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2]. Konsistent bedeutet also, dass die Daten keine Widersprüche enthalten. Persistent bedeutet, dass die Daten dauerhaft verfügbar bleiben.

Zur Konsistenz ergänzen die Ausschnitte: Redundante, mehrfach gespeicherte Daten können bei Änderungen inkonsistent werden, weil sie nur teilweise angepasst werden. Dadurch entstehen Datenbank-Anomalien mit veralteten oder widersprüchlichen Informationen [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Zur Sicherung der Konsistenz hilft der Transaktionsmanager, indem er überwacht, dass zusammenhängende Befehle vollständig und korrekt ausgeführt werden; schlägt ein Teil fehl, wird alles rückgängig gemacht [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6]. Der Lock-Manager verhindert, dass mehrere Nutzer gleichzeitig dieselben Daten ändern. Der Recovery-Manager sorgt nach einem Fehler, etwa einem Stromausfall, dafür, dass das System wieder in einen korrekten Zustand kommt [Grundlegende Definitionen, 00:04:11 - 00:05:19, Folie 6].

Was Persistenz genau technisch bedeutet, also wie die Daten konkret dauerhaft gespeichert werden, wird in den Ausschnitten nur angedeutet: Die Daten liegen auf einem dauerhaften Speichermedium wie einer Festplatte, das über den Disk-Manager angesprochen wird [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6]. Dazu finden sich in den Ausschnitten keine weiteren Details.

## 4. Was ist der Unterschied zwischen einer Entität, einem Entitätstyp und einem Attribut? Kannst du mir das anhand einer Studentendatenbank erklären?

*stoff · Fundstelle richtig · Ähnlichkeit 0.898 · Claude*

Ein **Entitätstyp** ist die Klasse bzw. Tabelle, z. B. „Student“. Er beschreibt eine Gruppe gleichartiger Objekte [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4].

Eine **Entität** ist ein einzelnes, individuell identifizierbares Objekt dieser Klasse, also eine konkrete Tabellenzeile, auch Tupel oder Datensatz genannt [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4]. Im Beispiel wäre das der Student „Fichte“ mit der Matrikelnummer 26120 [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19].

Ein **Attribut** ist eine Eigenschaft einer Entität und entspricht einer Spalte der Tabelle [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4]. Bei den Studenten sind das etwa Matrikelnummer und Name [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19].

**Zusammengefasst an der Studentendatenbank:**
- Entitätstyp: Student (die Tabelle)
- Entität: Student Fichte, Matrikelnummer 26120 (eine Zeile)
- Attribute: Matrikelnummer, Name (die Spalten)

Die Matrikelnummer dient dabei als Primärschlüssel, weil sie jeden Studierenden eindeutig identifiziert [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19].

## 5. Wie unterscheiden sich das konzeptuelle, das logische und das physische Datenbankschema voneinander?

*stoff · Fundstelle richtig · Ähnlichkeit 0.886 · Claude*

Das konzeptuelle, das logische und das physische Datenbankschema unterscheiden sich in ihrem Detaillierungsgrad und Zweck:

- **Konzeptuelles Datenbankschema** (auch Semantisches Datenmodell, SDM): Es entsteht im fachlichen Entwurf. Relevante Objekte der realen Welt, ihre Eigenschaften und Beziehungen werden erhoben und grafisch sowie textuell beschrieben. Es entspricht dem fachlichen Modell aus der objektorientierten Analyse [Grundlegende Definitionen, 00:09:50 - 00:10:27, Folie 11].

- **Logisches Datenbankschema**: Das konzeptuelle Modell wird um datentechnische Angaben wie Feldformate, Feldlängen und Datentypen erweitert. Es muss den Regeln des gewählten Datenbankmodells folgen, meist dem relationalen Modell mit Tabellen, Spalten und Schlüsseln. Diese Phase wird auch Designphase genannt [Grundlegende Definitionen, 00:10:01 - 00:11:01, Folie 12].

- **Physisches Datenbankschema**: Das logische Modell wird in der Syntax des konkreten Datenbanksystems formuliert, z. B. in SQL. Es ist die Grundlage für die tatsächliche technische Erzeugung und Befüllung der Datenbank [Grundlegende Definitionen, 00:10:01 - 00:11:01, Folie 12].

Zusammengefasst: Das konzeptuelle Schema beschreibt *was* gespeichert wird, das logische Schema *wie* es datenmodellgerecht strukturiert wird, und das physische Schema *womit* (in welchem DBMS-Dialekt) es technisch umgesetzt wird.

## 6. Warum haben Datenmodelle meistens eine längere Lebensdauer als die Software, die darauf zugreift?

*stoff · Fundstelle richtig · Ähnlichkeit 0.897 · Claude*

Datenmodelle haben in der Regel eine wesentlich längere Lebensdauer als Funktionen, Prozesse und die Software selbst. Der Grund: Daten sind stabil, Funktionen sind es nicht. Daten werden auch dann weiter genutzt, wenn die Software, die sie ursprünglich verarbeitet hat, ersetzt wird [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10].

Daraus folgt, dass Daten grundsätzlich allen Anwendungen zur Verfügung stehen sollten, die sie benötigen, und nicht nur einer bestimmten IT-Anwendung gehören sollten [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10].

## 7. Was ist der Unterschied zwischen Selektion und Projektion in der Relationenalgebra?

*stoff · Fundstelle richtig · Ähnlichkeit 0.903 · Claude*

Die Vorlesungsausschnitte behandeln die Relationenalgebra nur kurz: Projektion und Selektion werden dort als zwei der sechs Grundoperationen genannt, und im Transkript wird erklärt, dass die Projektion bestimmte Spalten auswählt, die Selektion dagegen bestimmte Zeilen, die einem Kriterium entsprechen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

Der Unterschied liegt also darin, was ausgewählt wird:
- **Projektion:** Auswahl von Spalten (Attributen) einer Relation.
- **Selektion:** Auswahl von Zeilen (Tupeln), die eine Bedingung erfüllen.

Eine genauere Definition der Operatoren mit Formelschreibweise oder Beispielen ist in den bereitgestellten Ausschnitten nicht enthalten. Die übrigen Ausschnitte aus der Linearen Algebra behandeln Mengen und Mengenoperationen und haben keinen Bezug zu diesen Operationen.

## 8. Wie hängen SQL und die CRUD-Operationen zusammen? Welche SQL-Befehle entsprechen den einzelnen Operationen?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.897 · Claude*

SQL ist die Sprache, mit der sich die CRUD-Operationen in relationalen Datenbanken umsetzen lassen. Die Vorlesung nennt SQL als Mittel zum Definieren von Datenstrukturen sowie zum Einfügen, Verändern, Löschen und Abfragen von Datenbeständen [Grundlegende Definitionen, 00:13:17 - 00:13:44, Folie 15]. Die CRUD-Operationen selbst sind create (Datensatz anlegen), read (Datensatz auslesen), update (Datensatz aktualisieren) und delete (Datensatz löschen) [Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17].

Die Zuordnung zu konkreten SQL-Befehlen wird in den Ausschnitten nicht ausdrücklich genannt. Aus der Beschreibung ergibt sich aber folgende Entsprechung:
- create entspricht dem Einfügen (INSERT)
- read entspricht dem Abfragen (SELECT)
- update entspricht dem Verändern (UPDATE)
- delete entspricht dem Löschen (DELETE)

Diese Zuordnung beruht auf meiner Ableitung aus den Begriffen der Vorlesung, nicht auf einer Fundstelle.

Die Vorlesung erläutert außerdem, dass SQL auf der relationalen Algebra basiert und standardisiert ist, sodass viele Datenbanksysteme sie unterstützen, wenn auch mit kleinen Dialektunterschieden [Grundlegende Definitionen, 00:13:44 - 00:14:19, Folie 16]. Die CRUD-Operationen werden häufig über eine Persistenz-Schicht umgesetzt, und an deren unterstem Ende werden sie tatsächlich ausgeführt, nämlich dort, wo der direkte Datenbankzugriff erfolgt [Grundlegende Definitionen, 00:14:55 - 00:15:36, Folie 18].

## 9. Wenn ich mein Datenbankmanagementsystem wechsle, muss ich dann mein komplettes Datenmodell neu erstellen?

*teilweise · ABGELEHNT · Ähnlichkeit 0.866 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind das Datenbankmanagementsystem als Komponente, die das Datenbankmodell festlegt [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5], sowie die Langlebigkeit von Datenmodellen gegenüber Software [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10].

Der Vollständigkeit halber: Laut den Ausschnitten legt das DBMS das Datenbankmodell fest und entscheidet maßgeblich über Funktionalität und Geschwindigkeit des Systems [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5]. Außerdem gilt, dass Daten in der Regel länger leben als Software und deshalb allen Anwendungen zur Verfügung stehen sollten [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10]. Ob und wie sich ein Wechsel des DBMS auf das Datenmodell auswirkt, wird in den Ausschnitten jedoch nicht behandelt.

## 10. Woher weiß ich bei der Erstellung eines ER-Diagramms, ob etwas ein eigener Entitätstyp oder nur ein Attribut sein sollte?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Die Ausschnitte behandeln zwar die Bausteine des ER-Modells, aber nicht ausdrücklich das Abgrenzungskriterium zwischen Entitätstyp und Attribut. Dazu habe ich in den Vorlesungen nichts gefunden.

Verwandte Themen in den Ausschnitten sind die Definitionen von Entitätstyp, Beziehung und Attribut [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4] sowie die Unterscheidung zwischen starken und schwachen Entitätstypen [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

Was sich aus den Definitionen ableiten lässt: Ein Attribut ist eine Eigenschaft einer Entität und entspricht einer Spalte einer Tabelle [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7]. Ein Entitätstyp ist dagegen eine Klasse von individuell identifizierbaren Objekten [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4]. Eine Faustregel, die daraus folgt, ist daher: Wenn es sich um eine Eigenschaft handelt, die einfach einen Wert beschreibt, ist es ein Attribut. Wenn es sich um Objekte handelt, die man eindeutig identifizieren will und die mit anderen Objekten in Beziehung stehen, ist es ein Entitätstyp. Das Kriterium, wann genau welches Vorgehen gewählt wird, wird in den Ausschnitten nicht näher erläutert.

## 11. Warum braucht man bei einer N:M-Beziehung eigentlich eine zusätzliche Tabelle?

*stoff · Fundstelle richtig · Ähnlichkeit 0.863 · Claude*

Bei einer N:M-Beziehung kann jeder Datensatz in Tabelle R keinem, einem oder mehreren Datensätzen in Tabelle S zugeordnet sein – und umgekehrt. Eine solche Beziehung lässt sich in einer relationalen Datenbank nicht direkt abbilden, weil ein Fremdschlüssel in einer Tabelle immer nur einen Bezugswert aufnehmen kann.

Deshalb wird eine separate Verknüpfungstabelle erstellt. Sie enthält die Primärschlüssel beider Tabellen als Fremdschlüssel, und die Kombination dieser beiden Attribute bildet ihren zusammengesetzten Primärschlüssel [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17]. Technisch betrachtet ergibt sich dadurch, dass eine N:M-Beziehung in Wirklichkeit zwei 1:N-Beziehungen ist [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].

Die Verknüpfungstabelle kann zusätzlich Attribute enthalten, die nur die Beziehung selbst betreffen, etwa ein Anmelddatum oder eine Rollenbezeichnung [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].

Die Vorlesungsausschnitte behandeln Verknüpfungstabellen zwar ausführlich, aber nicht, wie sich daraus Einschränkungen bei Änderungen oder Abfragen ergeben.

## 12. Was ist der Unterschied zwischen einem Primärschlüssel, einem Fremdschlüssel und einem Schlüsselkandidaten?

*stoff · Fundstelle richtig · Ähnlichkeit 0.904 · Claude*

Ein **Schlüsselkandidat** ist ein Attribut oder eine Attributkombination, die einen Datensatz eindeutig identifiziert und daher prinzipiell als Primärschlüssel infrage kommt. Eine Tabelle kann mehrere solcher Kandidaten haben [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10].

Der **Primärschlüssel** ist der eine Schlüssel, auf den man sich aus den Kandidaten festlegt. Er ist minimal, identifiziert jede Entität eindeutig und wird in der Praxis oft als künstliches, einfaches Attribut gewählt, etwa eine Mitarbeiternummer oder eine ID [Datenmodellierung mit ERD, 00:03:53 - 00:04:32, Folie 6]. Ein Beispiel: In einer Mitarbeitertabelle wären Mitarbeiternummer und Name Kandidaten, gewählt wird aber die Mitarbeiternummer, weil zwei Mitarbeiter denselben Namen haben können [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10].

Ein **Fremdschlüssel** ist dagegen kein Identifikationsmerkmal der eigenen Tabelle, sondern verweist auf den Primärschlüssel einer anderen Tabelle und realisiert so Beziehungen. Bei einer 1:N-Beziehung übernimmt die N-Seite den Primärschlüssel der 1-Seite als Fremdschlüssel, behält aber einen eigenen Primärschlüssel [Datenmodellierung mit ERD, 00:10:49 - 00:11:27, Folie 16]. Bei einer 1:1-Beziehung wird der Fremdschlüssel zusätzlich als Primärschlüssel der Tabelle verwendet [Datenmodellierung mit ERD, 00:09:57 - 00:10:49, Folie 15].

Zusammengefasst: Schlüsselkandidaten sind mögliche Primärschlüssel, der Primärschlüssel ist der final gewählte Schlüssel einer Tabelle, und der Fremdschlüssel ist ein Verweis auf den Primärschlüssel einer anderen Tabelle.

## 13. Warum sollte man eine 1:1-Beziehung möglichst vermeiden und wann wäre sie trotzdem sinnvoll?

*stoff · Fundstelle richtig · Ähnlichkeit 0.861 · Claude*

Eine 1:1-Beziehung sollte man möglichst vermeiden, weil die Informationen, die auf diese Weise in Beziehung stehen, meist problemlos in einer einzigen Tabelle untergebracht werden können [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].

Sinnvoll ist sie trotzdem in zwei Fällen:
- **Aufteilung wegen Komplexität:** Wenn eine Tabelle sehr umfangreich wird, kann man sie in zwei Tabellen aufteilen [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].
- **Isolation aus Zugriffsgründen:** Ein Teil der Tabelle kann getrennt werden, etwa aus Gründen der Zugriffsrechte oder des Datenschutzes [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].

Im gesprochenen Transkript werden als Gründe Performance bzw. Berechtigungen genannt [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].

## 14. Wie würde ich eine Datenbank modellieren, in der Studierende mehrere Vorlesungen besuchen und für jede Vorlesung eine individuelle Note erhalten?

*stoff · Fundstelle richtig · Ähnlichkeit 0.887 · Claude*

Die Vorlesungen behandeln die Modellierung einer N-zu-M-Beziehung zwischen Studierenden und Vorlesungen: Ein Student kann mehrere Vorlesungen hören und eine Vorlesung von mehreren Studierenden besucht werden. Dafür wird eine eigenständige Relationstabelle mit den Attributen Matrikelnummer und Vorlesungsnummer verwendet [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19]; [Datenmodellierung mit ERD, 00:14:25 - 00:15:35, Folie 19]. Ein Beispiel dafür ist die Tabelle „hört“, in der etwa Jonas (25403) die Vorlesung 5001 hört und Fichte (26120) die Vorlesungen 5001 und 5045 [Datenmodellierung mit ERD, 00:15:36 - 00:16:24, Folie 19].

Zur Frage nach einer individuellen Note pro Vorlesung ist in den Ausschnitten nichts enthalten. Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind Entitätstypen, Beziehungen, Attribute sowie Primär- und Fremdschlüssel [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4].

Ein sinnvoller Ansatz auf Basis des Gezeigten: Die Note ist eine Eigenschaft der konkreten Verbindung zwischen Student und Vorlesung. Sie könnte daher als zusätzliches Attribut in der Relationstabelle „hört“ ergänzt werden, deren Primärschlüssel sich aus Matrikelnummer und Vorlesungsnummer zusammensetzt. Ob dieser Ansatz in den Vorlesungen so behandelt wird, lässt sich aus den Ausschnitten nicht entnehmen.

## 15. Was ist ein schwacher Entitätstyp und warum kann dieser nicht unabhängig von einem starken Entitätstyp existieren?

*stoff · Fundstelle richtig · Ähnlichkeit 0.917 · Claude*

Ein schwacher Entitätstyp kann nicht allein durch seine eigenen Attribute identifiziert werden. Deshalb benötigt er einen Fremdschlüssel, der auf den Primärschlüssel des starken Entitätstyps verweist. Zusammen mit den übrigen Attributen bildet dieser Fremdschlüssel den (zusammengesetzten) Primärschlüssel des schwachen Entitätstyps [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

Er kann nicht unabhängig existieren, weil er logisch und funktional an den starken Entitätstyp gebunden ist, von dem er strukturell abhängt. Der starke Entitätstyp ist ihm übergeordnet [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

Zum Vergleich aus der Objektorientierung: Dies ähnelt einer Komposition, bei der ein Teil nur zusammen mit seinem Ganzen bestehen kann, oder einer Vererbungshierarchie, bei der die Unterklasse ohne die Oberklasse keinen Sinn ergibt [Datenmodellierung mit ERD, 00:17:35 - 00:17:55, Folie 20].

## 16. Was passiert mit den Bestellungen eines Kunden, wenn ich den Kunden aus der Datenbank lösche? Welche Möglichkeiten habe ich dabei?

*stoff · Fundstelle richtig · Ähnlichkeit 0.855 · Claude*

Beim Löschen eines Kunden hängt das Verhalten von der Einstellung ON DELETE beim Fremdschlüssel ab. Die Vorlesung nennt dafür vier Aktionen: CASCADE, SET NULL, NO ACTION und RESTRICT [Datenmodellierung mit ERD, 00:23:06 - 00:23:58, Folie 28]. Welche davon konkret für Bestellungen gilt, wird in den Ausschnitten nicht erläutert. Dort steht nur allgemein, was die Aktionen auslösen sollen, nicht aber, wie sie sich bei Bestellungen auswirken.

Die Ausschnitte erklären jedoch, was die Löschregel im Bankbeispiel bedeutet: Wird ein Kunde gelöscht, müssen auch seine Konten bzw. Depots gelöscht werden [Datenmodellierung mit UML, 00:01:58 - 00:02:26, Folie 6]. Das entspricht dem Verhalten CASCADE, also dem Mitlöschen abhängiger Datensätze. Bei Bestellungen wäre dies analog die Möglichkeit, sie zusammen mit dem Kunden zu löschen.

Zur Wahrung der referenziellen Integrität legt man diese Verhalten beim Anlegen des Fremdschlüssels fest, damit keine verwaisten Datensätze entstehen [Datenmodellierung mit ERD, 00:23:06 - 00:23:58, Folie 28].

Welche Aktion für Bestellungen konkret sinnvoll ist, wird in den Ausschnitten nicht behandelt.

## 17. Kann eine Tabelle gleichzeitig mehrere Fremdschlüssel besitzen, die auf dieselbe Tabelle verweisen? Wie würde man beispielsweise eine Vorgesetztenbeziehung modellieren?

*stoff · Fundstelle richtig · Ähnlichkeit 0.899 · Claude*

Ja, eine Tabelle kann mehrere Fremdschlüssel besitzen, die auf dieselbe Tabelle verweisen. Das ist der Fall bei einer reflexiven Beziehung, also wenn eine Beziehung innerhalb derselben Tabelle besteht [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

Bei einer Vorgesetztenbeziehung (IstVorgesetzterVon) gilt: Jeder Mitarbeitende kann mehrere Untergebene haben, und jeder Untergebene kann mehrere Vorgesetzte haben. Es handelt sich also um eine N:M-Beziehung innerhalb der Tabelle Personal. Dafür wird eine eigene Verknüpfungstabelle IstChefVon angelegt [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18]:

- Die Tabelle enthält zwei Spalten, Vorgesetzter und Untergebener.
- Beide sind Fremdschlüssel, die auf die Spalte Personalnummer der Tabelle Personal verweisen.
- Die Kombination aus Vorgesetzter und Untergebener bildet den zusammengesetzten Primärschlüssel.

Allgemein gilt für N:M-Beziehungen, dass die Verbindungstabelle die Primärschlüssel beider Partner als Fremdschlüssel enthält und diese gemeinsam den Primärschlüssel bilden [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].

## 18. Was unterscheidet die Chen-Notation von der Krähenfußnotation und kann man mit beiden dieselben Sachverhalte darstellen?

*stoff · Fundstelle richtig · Ähnlichkeit 0.867 · Claude*

**Unterschied:** Bei der Chen-Notation werden Entitäten als Rechtecke, Beziehungen als Rauten und Attribute als eigene Elemente dargestellt; Kardinalitäten stehen direkt an den Verbindungslinien, z. B. "1" und "N" [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23]. In der Krähenfuß-Notation (Martin-Notation) werden Beziehungen als einfache Linien dargestellt, und die Kardinalität wird über grafische Symbole an den Linienenden ausgedrückt: ein kleiner Kreis für "optional", ein senkrechter Strich für "genau 1" und ein Krähenfuß für "viele" [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23].

**Gleiche Sachverhalte:** Ja, beide Notationen können dieselben Inhalte darstellen, nämlich Entitäten, Beziehungen und Kardinalitäten. Die Vorlesung zeigt dies am Beispiel "Person geboren in Geburtsort", das in Chen-, UML- und Krähenfuß-Notation dargestellt wird [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23]. Die Krähenfuß-Notation gilt dabei als weit verbreitete Werkzeug-Notation im Information Engineering [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22].

Zu den Attributen, die in der Krähenfuß-Notation typischerweise nicht als eigene Elemente erscheinen, finden sich in den vorliegenden Ausschnitten keine Angaben.

## 19. Warum muss man Datenbanken überhaupt normalisieren? Was wäre so schlimm daran, alles in einer großen Tabelle zu speichern?

*stoff · Fundstelle richtig · Ähnlichkeit 0.890 · Claude*

Die Ausschnitte beantworten die Frage nur teilweise.

Normalisierung dient dazu, eine Tabellenstruktur so aufzuteilen, dass keine vermeidbaren Redundanzen mehr vorhanden sind [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2]. Bei redundanter Speicherung können Daten bei Änderungen nur teilweise und unvollständig angepasst werden, wodurch sie obsolet oder widersprüchlich werden. Diese Effekte nennt man Datenbank-Anomalien. Außerdem belegt mehrfache Speicherung derselben Daten unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2]. Als Beispiel: Ist die Adresse eines Kunden in mehreren Datensätzen gespeichert, müssten bei einer Änderung alle Vorkommen angepasst werden [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Transkript].

Nicht behandelt wird in den Ausschnitten, wie genau eine große Tabelle konkret zu Anomalien führt (etwa Einfüge-, Lösch- oder Änderungsanomalien im Detail).

## 20. Kannst du mir den Unterschied zwischen der ersten, zweiten und dritten Normalform anhand eines einfachen Beispiels erklären?

*stoff · Fundstelle richtig · Ähnlichkeit 0.865 · Claude*

Die Ausschnitte erklären die 2NF und 3NF, zur 1NF gibt es jedoch keinen Ausschnitt. Die Erklärung der 1NF kann ich daher nicht aus den Vorlesungen belegen. Das folgende Beispiel zur 2NF und 3NF stützt sich auf die Ausschnitte:

**Zweite Normalform (2NF):** Jedes Nichtschlüsselattribut muss vom *gesamten* Primärschlüssel abhängen, nicht nur von einem Teil davon [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Die Vorlesung nennt dafür das Beispiel eines zusammengesetzten Schlüssels: Hängt ein Attribut nur von einer der beiden Schlüsselspalten ab, liegt eine partielle Abhängigkeit vor, die gegen die 2NF verstößt.

**Dritte Normalform (3NF):** Die 3NF baut auf der 2NF auf und verbietet zusätzlich transitive Abhängigkeiten. Kein Nichtschlüsselattribut darf von einem anderen Nichtschlüsselattribut abhängen [Normalisierung und Normalformen, 00:10:08 - 00:10:43, Folie 17].

**Beispiel Kundentabelle** [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18]: Enthält die Tabelle Kundennummer, Kundentyp, Vor- und Nachname sowie Firmenname, ist das Vorhandensein eines Namens oder Firmennamens vom Kundentyp abhängig, nicht direkt vom Primärschlüssel. Das ist eine transitive Abhängigkeit und verletzt die 3NF.

Kurz gesagt: Die 2NF betrifft die Abhängigkeit vom *ganzen* Schlüssel, die 3NF die Abhängigkeit *direkt* vom Schlüssel statt über Umwege.

## 21. Was bedeutet es, dass ein Attribut atomar sein muss? Darf ich mehrere Telefonnummern in einer einzigen Zelle speichern?

*stoff · Fundstelle richtig · Ähnlichkeit 0.859 · Claude*

Atomar bedeutet, dass jeder Wert in einem Datenfeld genau eine, nicht weiter zerlegbare Information enthält. Die Erste Normalform verlangt, dass alle Informationen einer Tabelle atomar vorliegen, sodass jede Information eine eigene Spalte bekommt [Normalisierung und Normalformen, 00:03:09 - 00:03:36, Folie 6]. Zusammengesetzte Felder wie ganze Adressen oder Listen in einer Zelle sind daher nicht zulässig; Straße, Hausnummer, Postleitzahl und Ort werden jeweils separat gespeichert [Normalisierung und Normalformen, 00:03:09 - 00:03:36, Folie 6].

Zu Ihrer Frage: Mehrere Telefonnummern in einer einzigen Zelle zu speichern, verletzt die Erste Normalform. Die Ausschnitte nennen dafür keine ausdrückliche Lösung. Aus dem Prinzip der atomaren Werte ergibt sich aber, dass die Telefonnummern entweder auf mehrere Spalten verteilt oder, bei variabler Anzahl, in eine eigene Tabelle mit Fremdschlüssel ausgelagert werden müssten. Die konkrete Umsetzung dieser Lösung wird in den betrachteten Vorlesungsausschnitten nicht behandelt.

## 22. Was ist der Unterschied zwischen einer partiellen und einer transitiven Abhängigkeit?

*stoff · Fundstelle richtig · Ähnlichkeit 0.852 · Claude*

Die Vorlesung behandelt die transitive Abhängigkeit, die partielle Abhängigkeit wird in den vorliegenden Ausschnitten nicht erklärt.

Eine transitive Abhängigkeit liegt vor, wenn ein Nichtschlüsselattribut nicht direkt vom Primärschlüssel abhängt, sondern über ein anderes Nichtschlüsselattribut. Beispiel: Ob ein Name oder ein Firmenname eingetragen ist, hängt vom Kundentyp ab und nicht direkt von der Kundennummer [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18]. Dieser Verstoß gegen die dritte Normalform wird durch die Aufteilung in Kunde, Privatkunde und Geschäftskunde behoben [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19].

Zur partiellen Abhängigkeit (Verstoß gegen die zweite Normalform) finden sich in den Ausschnitten nur Verweise, eine Definition fehlt dort.

## 23. Wenn meine Tabelle nur einen einfachen Primärschlüssel besitzt und bereits in der ersten Normalform ist, befindet sie sich dann automatisch in der zweiten Normalform?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Ja, laut den Vorlesungsausschnitten ist das der Fall. Die 2NF verlangt, dass sich die Tabelle in der 1NF befindet und dass jedes Nichtschlüsselattribut vom vollen Primärschlüssel abhängt, nicht nur von einem Teil davon [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Besteht der Primärschlüssel nur aus einem einzigen Attribut, kann es keine partielle Abhängigkeit von "einem Teil des Schlüssels" geben. Die Bedingung ist damit ohne weitere Prüfung erfüllt. Im Transkript wird die partielle Abhängigkeit ausdrücklich nur für zusammengesetzte Schlüssel beschrieben [Normalisierung und Normalformen, 00:06:04 - 00:06:37, Folie 10].

## 24. Welche konkreten Probleme können entstehen, wenn die Adresse eines Kunden bei jeder seiner Bestellungen erneut gespeichert wird?

*stoff · Fundstelle richtig · Ähnlichkeit 0.862 · Claude*

Wenn die Adresse eines Kunden bei jeder Bestellung erneut gespeichert wird, entstehen vor allem Redundanzen. Die Lernunterlagen beschreiben dies so: Dieselben Adressdaten tauchen mehrfach auf, was zu Redundanz und damit zu einer Verletzung der dritten Normalform führt [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20].

Daraus ergeben sich folgende Probleme:

- **Inkonsistenz bei Änderungen:** Ändert sich die Adresse, müssten alle Vorkommen angepasst werden. Geschieht das nicht vollständig, entstehen veraltete oder widersprüchliche Daten. Man spricht dann von Datenbank-Anomalien [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].
- **Unnötiger Speicherplatz:** Dieselben Daten werden mehrfach gespeichert und belegen unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].
- **Fehlende Abhängigkeit vom Primärschlüssel:** Die Adressdaten hängen nicht direkt vom Primärschlüssel ab, sondern bilden ein eigenes Datenobjekt. Die Lösung besteht darin, eine zentrale Adress-Tabelle einzuführen, auf die Kunden nur noch über eine Adress-ID verweisen [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

Die Vorlesung nennt außerdem eine Feinoptimierung: Zwischen PLZ und Ort besteht eine weitere Abhängigkeit, die über eine separate PLZ-Ort-Tabelle verwaltet werden kann [Normalisierung und Normalformen, 00:12:37 - 00:13:07, Folie 22].

Zu den konkreten Auswirkungen auf die Bestellungen selbst (z. B. Bestellhistorie bei Adressänderungen) finde ich in den Ausschnitten keine weiteren Angaben.

## 25. Wenn ich alle Tabellen normalisiere und dadurch immer mehr Tabellen entstehen, wird meine Datenbank dann nicht irgendwann langsamer?

*stoff · Fundstelle richtig · Ähnlichkeit 0.884 · Claude*

Die Frage ist nur teilweise beantwortbar. Die Ausschnitte sagen, dass Normalisierung zu mehr Tabellen führt, die über Primär- und Fremdschlüssel verbunden sind, und dass dadurch Suchanfragen komplexer werden [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23]. Ob das Gesamtsystem dadurch tatsächlich langsamer wird, wird so nicht ausgeführt, und genau daraus ergibt sich die Frage nach den Auswirkungen auf Suchanfragen.

Zur Einordnung: Laut der Vorlesung ist die dritte Normalform ein guter Kompromiss. Sie gewährleistet Konsistenz und Effizienz, ohne die Performance unnötig zu belasten, und ist für die meisten Anwendungen ausreichend [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23]. Man muss also nicht unbedingt jede Tabelle maximal zerlegen.

Nicht behandelt wird in den Ausschnitten, wie stark sich zusätzliche Joins konkret auf die Abfragegeschwindigkeit auswirken oder wie man dies optimiert.

## 26. In der Vorlesung wurde erwähnt, dass man die zweite Normalform teilweise schon durch die Erstellung eines ER-Diagramms erreicht. Bedeutet das, dass ein gutes ER-Diagramm die Normalisierung überflüssig macht?

*stoff · Fundstelle richtig · Ähnlichkeit 0.886 · Claude*

Nein, das lässt sich aus den Ausschnitten nicht schließen. Die Normalisierung wird in den Ausschnitten nur insofern erwähnt, als die 2NF „meistens schon indirekt erreicht“ wird, wenn der Entwickler ein ER-Diagramm erstellt [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Das Wort „meistens“ zeigt, dass es Ausnahmen gibt, und eine Prüfung auf Normalformen wird daher nicht als überflüssig dargestellt.

Die Definition der 2NF lautet: Ein Relationstyp befindet sich in der 2NF, wenn er in der 1NF ist und jedes Attribut vom vollen Primärschlüssel abhängt, nicht nur von einem Teil davon [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Ein ER-Diagramm garantiert dies nicht automatisch.

Zum Thema ER-Diagramm selbst, also ob es die Normalisierung ersetzt, werden in den Ausschnitten keine Aussagen gemacht.

## 27. Gibt es Situationen, in denen es sinnvoll ist, bewusst gegen eine Normalform zu verstoßen, beispielsweise bei einem Data Warehouse?

*teilweise · ABGELEHNT · Ähnlichkeit 0.854 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind die Normalformen (0NF bis 3NF), transitive Abhängigkeiten und die Adress-Auslagerung in eine eigene Tabelle [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

## 28. Warum verwendet man bei der Datenmodellierung UML-Klassendiagramme, obwohl UML eigentlich auch zur Softwaremodellierung gedacht ist?

*stoff · Fundstelle richtig · Ähnlichkeit 0.894 · Claude*

Die Ausschnitte beantworten die Frage nur teilweise. Sie zeigen, dass UML-Klassendiagramme heute als Standard zur Modellierung von Datenstrukturen gelten und in ISO-Normen als zeitgemäßer Ersatz für klassische ER-Diagramme empfohlen werden [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22]. Die Vorlesung nennt außerdem, dass man sich bei der Datenmodellierung nur für Klassenattribute und deren Beziehungen interessiert, während Operationen und Methoden keine Rolle spielen [Datenmodellierung mit UML, 00:00:00 - 00:00:53, Folie 2]. Attribute erhalten dabei Java-Datentypen, damit die spätere Umsetzung in Java oder relationalen Datenbanken erleichtert wird [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

Warum genau UML auch für die Datenmodellierung gewählt wird, obwohl es primär ein Softwaremodellierungswerkzeug ist, wird in den Ausschnitten nicht ausdrücklich begründet. Hier fehlt also die Begründung.

## 29. Was ist der Unterschied zwischen einer Assoziation, einer Aggregation und einer Komposition?

*stoff · Fundstelle richtig · Ähnlichkeit 0.890 · Claude*

Eine Assoziation ist die allgemeine Verbindung zwischen zwei Klassen. Aggregation und Komposition sind Sonderformen davon, die eine Teil-Ganzes-Beziehung beschreiben. Der Unterschied liegt in der Abhängigkeit des Teils vom Ganzen:

- **Aggregation:** Das Teil kann auch ohne das Ganze existieren. Beispiel: Ein Student kann Teil einer Übungsgruppe sein, existiert aber auch ohne sie [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14]. Ebenso kann ein Rad einzeln gelagert sein, ohne zu einem Auto zu gehören [Datenmodellierung mit UML, 00:07:10 - 00:07:28, Folie 15].

- **Komposition:** Das Teil kann nicht ohne sein Ganzes existieren. Wird das Ganze gelöscht, wird auch das Teil gelöscht. Beispiel: Ein Raum existiert nicht ohne sein Haus [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14]. Ebenso verschwinden beim Löschen eines Verzeichnisses alle enthaltenen Dateien [Datenmodellierung mit UML, 00:07:32 - 00:07:56, Folie 16].

- **Assoziation:** Hierzu gehört die allgemeine Verbindung ohne Aussage über Teil-Ganzes-Abhängigkeiten. Zusätzlich kann eine Assoziation eigene Attribute besitzen; dann spricht man von einer Assoziationsklasse [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

Zur grafischen Unterscheidung: Bei der Aggregation wird eine leere Raute verwendet, bei der Komposition eine ausgefüllte Raute [Datenmodellierung mit UML, 00:07:32 - 00:07:56, Folie 16].

## 30. Ich verstehe die Multiplizitäten nicht ganz. Was ist der Unterschied zwischen 0..*, 1..* und 0..1?

*stoff · Fundstelle richtig · Ähnlichkeit 0.873 · Claude*

Die Multiplizitäten geben an, wie viele Objekte auf der anderen Seite einer Assoziation ein Objekt kennen kann oder muss.

- **0..\*** (unspezifiziert bzw. „kann, muss aber nicht“): Es können beliebig viele Objekte sein, auch keines. Die Beziehung ist also optional. [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4]
- **1..\*** (Muss-Assoziation): Es muss mindestens ein Objekt in Beziehung stehen, nach oben hin sind beliebig viele erlaubt. [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4]
- **0..1** (Kann-Assoziation mit Obergrenze): Es darf höchstens ein Objekt in Beziehung stehen, es muss aber keines sein. [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4]

Der entscheidende Unterschied liegt also in zwei Fragen: Ist die Beziehung verpflichtend (untere Grenze 1 statt 0)? Und wie viele Objekte sind maximal erlaubt (1 oder beliebig viele)?

**Beispiel Simultan-Schach:** Ein Spieler spielt zwischen einer und acht Partien gleichzeitig, jede Partie besteht aus genau zwei Spielern. Hier wird also eine Multiplizität wie 1..8 verwendet, und auf der Partie-Seite steht 2. [Datenmodellierung mit UML, 00:01:41 - 00:01:58, Folie 5]

Hinweis: Die Vorlesung behandelt die Multiplizitäten im Klassendiagramm; zur Notation der Grenzen (z. B. ob „0..\*“ oder „\*“ geschrieben wird) gibt es in den Ausschnitten keine genauere Angabe.

## 31. Was bedeutet die Navigierbarkeit einer Assoziation und welchen Einfluss hat sie auf die spätere Implementierung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.888 · Claude*

Die Navigierbarkeit einer Assoziation gibt an, in welcher Richtung eine Beziehung durchlaufen werden kann: Ein Objekt von A kann auf Objekte von B zugreifen, aber nicht notwendigerweise umgekehrt [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Bei einer bidirektionalen Assoziation ist der Zugriff in beide Richtungen möglich, bei einer einseitigen nur in eine Richtung; unspezifizierte Navigierbarkeit sagt nichts über die Gegenrichtung aus [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].

Für die Implementierung hat das folgende Konsequenz: Jeder Zugriff erfolgt über einen Methodenaufruf, daher muss ein A-Objekt eine Referenz auf ein B-Objekt besitzen, wenn es B kennen können muss [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Die Referenz muss nicht immer ausgeprägt sein, sie kann auch null sein [Datenmodellierung mit UML, 00:03:20 - 00:04:00, Folie 8]. Wird eine Assoziation nur in eine Richtung navigierbar modelliert, muss also nur in der einen Klasse eine Referenz angelegt werden; bei bidirektionaler Navigierbarkeit benötigen beide Klassen eine Referenz auf das jeweils andere Objekt [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].

Die Vorlesungsausschnitte enthalten keine Angaben zu konkreten Programmiersprachen oder Detailfragen zur Verwaltung der Referenzen darüber hinaus.

## 32. Wann benötigt man eine Assoziationsklasse anstelle einer gewöhnlichen Assoziation?

*stoff · Fundstelle richtig · Ähnlichkeit 0.870 · Claude*

Eine Assoziationsklasse benötigt man, wenn die Verbindung zwischen zwei Klassen selbst Attribute besitzt, die weder zur einen noch zur anderen Klasse gehören. Im Beispiel liefert ein Lieferant ein Produkt mit einem individuellen, mengenabhängigen Rabatt; dieser Rabatt gehört zur Verbindung zwischen Lieferant und Produkt und wird deshalb in einer eigenen Klasse dazwischen hinterlegt [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

## 33. Wie würde man einen Kunden modellieren, der entweder Privatkunde oder Geschäftskunde sein kann? Wäre hier eine Vererbung sinnvoll?

*stoff · Fundstelle richtig · Ähnlichkeit 0.866 · Claude*

Die Vorlesungsausschnitte beantworten nur einen Teil der Frage.

**Zur Modellierung als Vererbung:** In der Vorlesung wird Vererbung an Beispielen wie Person → Kunde, Mitarbeiter, Student oder Tier → Hund, Katze, Maus erklärt, bei denen eine Oberklasse immer weiter spezifiziert wird [Datenmodellierung mit UML, 00:05:18 - 00:05:45, Folie 12]. Dieses Prinzip spricht dafür, Privatkunde und Geschäftskunde als Unterklassen einer gemeinsamen Klasse Kunde zu modellieren.

**Zur Normalisierung:** Die Vorlesung zeigt außerdem, dass Kunde mit Kundennummer und Adresse als allgemeine Tabelle bestehen bleibt, während Privatkunde (Vorname, Nachname) und Geschäftskunde (Firmenname) als spezialisierte Tabellen über die Kundennummer verbunden werden. So hängt jedes Attribut direkt vom Primärschlüssel ab und es entstehen keine transitiven Abhängigkeiten [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19]. Auf Folie 13 wird zudem die Kundennummer als Primärschlüssel eingeführt, von dem die übrigen Attribute abhängen [Normalisierung und Normalformen, 00:07:13 - 00:07:39, Folie 13].

**Nicht behandelt:** Ob sich eine Vererbung im konkreten Fall „entweder Privatkunde oder Geschäftskunde“ (also eine Ausschließlichkeitsbedingung) besonders eignet, wird in den Ausschnitten nicht erläutert.

## 34. Wie lässt sich eine Komposition aus einem UML-Klassendiagramm mithilfe von Fremdschlüsseln und Löschregeln in einer relationalen Datenbank umsetzen?

*teilweise · Fundstelle fehlt/falsch · Ähnlichkeit 0.872 · Claude*

Die bereitgestellten Ausschnitte behandeln zwar UML-Klassendiagramme, Multiplizitäten und die Umsetzung von N:M-Beziehungen über Verbindungstabellen mit Fremdschlüsseln. Sie erwähnen jedoch weder die UML-Komposition noch Löschregeln (etwa CASCADE) als Mittel zur Umsetzung in einer relationalen Datenbank.

Zur Umsetzung von Beziehungen mit Fremdschlüsseln findet sich in den Vorlesungen Folgendes:

- Eine N:M-Beziehung wird durch eine separate Verknüpfungstabelle realisiert, die die Primärschlüssel beider Tabellen als Fremdschlüssel enthält; beide zusammen bilden deren Primärschlüssel [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].
- Eine N:M-Beziehung lässt sich technisch als zwei 1:N-Beziehungen darstellen [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].
- Im UML-Klassendiagramm werden Assoziationen über Multiplizitäten beschrieben, die festlegen, wie viele Objekte miteinander verbunden sein können oder müssen [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4].

Zur Frage, wie eine Komposition (Teil-Ganzes-Beziehung) mit Löschregeln umgesetzt wird, habe ich in den Vorlesungen nichts gefunden. Die Vorlesungen behandeln außerdem keine Löschregeln wie ON DELETE CASCADE.

## 35. Kann man jede Vererbung aus einem UML-Klassendiagramm auch in einem relationalen Datenbankmodell abbilden?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.881 · Claude*

Die Vorlesungsausschnitte behandeln Vererbung in UML nur grundlegend: Die Oberklasse enthält die gemeinsamen Merkmale, die Unterklasse verfeinert oder ergänzt sie, und ein Objekt der Unterklasse ist zugleich ein Objekt der Oberklasse. In UML wird dies mit einem Pfeil mit weißer Spitze von der Unterklasse zur Oberklasse dargestellt [Datenmodellierung mit UML, 00:04:50 - 00:05:18, Folie 11].

Ob und wie sich Vererbung in einem relationalen Datenbankmodell abbilden lässt, wird in den vorliegenden Ausschnitten nicht behandelt. Die Ausschnitte erwähnen lediglich, dass UML-Klassendiagramme die spätere Umsetzung in Java oder relationalen Datenbanken erleichtern sollen [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3], gehen aber nicht auf Abbildungsregeln für Vererbung ein.

## 36. Wann sollte ich lieber ein ER-Diagramm und wann ein UML-Klassendiagramm zur Datenmodellierung verwenden?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.902 · Claude*

Die Ausschnitte beantworten diese Frage nur teilweise.

Ein ER-Modell eignet sich zur Beschreibung des fachlich-sachlichen Ausschnitts der realen Welt in der konzeptionellen Phase, um ein gemeinsames Verständnis zwischen Anwendern und Entwicklern zu schaffen, und später als Grundlage für den Entwurf relationaler Datenbanken [Datenmodellierung mit ERD, 00:00:00 - 00:00:57, Folie 2]. Die Ausdrucksstärke ist mit UML-Klassendiagrammen vergleichbar, wobei ER-Modelle nur die Daten darstellen, nicht die Funktionen oder Methoden [Datenmodellierung mit ERD, 00:00:57 - 00:01:46, Folie 3].

UML-Klassendiagramme gelten heute als Standard zur Datenmodellierung und werden in ISO-Normen als zeitgemäßer Ersatz für ER-Diagramme empfohlen [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22]. Zudem werden in UML-Klassendiagrammen Attribute mit Java-Datentypen wie int, String, Date oder BigDecimal versehen, was die spätere Umsetzung in Java oder relationalen Datenbanken erleichtern soll [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

Welche konkreten Entscheidungskriterien die Vorlesung für die Wahl zwischen beiden Diagrammarten nennt, wird in den Ausschnitten nicht behandelt.

## 37. Wie funktioniert eine Vektordatenbank und warum wird sie bei RAG-Systemen in Verbindung mit Large Language Models eingesetzt?

*fremd · richtig abgelehnt · Ähnlichkeit 0.849 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind relationale Datenbanksysteme, SQL und der interne Aufbau eines Datenbankmanagementsystems (DBMS) mit Transaktions-, Lock- und Recovery-Manager [Grundlegende Definitionen, 00:01:40 - 00:02:15, Folie 4] [Grundlegende Definitionen, 00:02:58 - 00:04:11, Folie 6].

## 38. Wie funktioniert der CAP-Satz bei verteilten Datenbanksystemen und warum kann man bei einer Netzwerkpartition nicht gleichzeitig vollständige Konsistenz und Verfügbarkeit garantieren?

*fremd · richtig abgelehnt · Ähnlichkeit 0.853 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. In den Ausschnitten kommen lediglich Grundlagen zu DBMS-Architektur mit Transaktions- und Lock-Manager [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6], Mengenoperationen [LinADI 1b, 00:17:11 - 00:18:12] sowie Normalisierung [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2] vor. Der CAP-Satz, verteilte Systeme und Netzwerkpartitionen werden darin nicht behandelt.

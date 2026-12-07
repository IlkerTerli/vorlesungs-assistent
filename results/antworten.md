# Antworten auf die Testfragen

## 1. Aus welchen zwei Teilen besteht ein Datenbanksystem?

*Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Ein Datenbanksystem besteht aus zwei Teilen:

1. **Datenbankmanagementsystem (DBMS):** die Verwaltungssoftware [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2]. Es vermittelt zwischen der Datenbasis und den Programmen bzw. Benutzenden und sorgt dafür, dass Daten korrekt gespeichert, gelesen, verändert oder gelöscht werden [Grundlegende Definitionen, 00:01:15 - 00:01:39, Folie 3].
2. **Datenbank (DB):** die Menge der zu verwaltenden Daten, auch „Datenbasis“ genannt [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].

## 2. Welche Aufgaben übernimmt ein Datenbankmanagementsystem?

*Fundstelle richtig · Ähnlichkeit 0.915 · Claude*

Ein Datenbankmanagementsystem (DBMS) übernimmt laut den Vorlesungen unter anderem folgende Aufgaben:

- **Strukturierte Speicherung:** Es organisiert intern die Speicherung der Daten in strukturierter Form. [Grundlegende Definitionen, 00:02:15, Folie 5]
- **Zugriffskontrolle:** Es kontrolliert alle lesenden und schreibenden Zugriffe auf die Datenbank und sorgt dafür, dass nur zulässige Operationen ausgeführt werden. [Grundlegende Definitionen, 00:02:15, Folie 5]
- **Festlegung des Datenmodells:** Es legt das zugrunde liegende Datenbankmodell fest, z. B. das relationale Modell. [Grundlegende Definitionen, 00:02:15, Folie 5]
- **Sicherung der Anforderungen:** Es hat einen Großteil der Anforderungen an eine Datenbank zu sichern. [Grundlegende Definitionen, 00:02:15, Folie 5]
- **Protokollierung und Wiederherstellung:** Es protokolliert alle Änderungen und sorgt dafür, dass entweder alles gespeichert oder alles zurückgesetzt wird, falls etwas schiefläuft. [Grundlegende Definitionen, 00:06:31, Folie 6]

Das DBMS bestimmt außerdem maßgeblich Funktionalität und Geschwindigkeit des Systems. [Grundlegende Definitionen, 00:02:15, Folie 5]

## 3. Wofür ist der Recovery-Manager zuständig?

*Fundstelle richtig · Ähnlichkeit 0.848 · Claude*

Der Recovery-Manager sorgt dafür, dass das System nach einem Fehler, etwa einem Stromausfall, wieder in einen korrekten Zustand zurückkehrt [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

Dazu protokolliert er alle Änderungen. Wenn etwas schiefläuft, sorgt er dafür, dass entweder alles gespeichert oder alles zurückgesetzt wird [Grundlegende Definitionen, 00:06:31 - 00:06:41, Folie 6].

## 4. Was macht der Lock-Manager in einem DBMS?

*Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Der Lock-Manager sorgt dafür, dass mehrere Nutzer oder Programme nicht gleichzeitig dieselben Daten ändern. Dazu vergibt er Sperren, um Kollisionen zu vermeiden [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

## 5. Was ist ein Skalarwert?

*Fundstelle richtig · Ähnlichkeit 0.842 · Claude*

Ein Skalarwert ist der konkrete einzelne Wert eines Attributs in einem Tupel, also ein bestimmtes Feld einer Tabelle, zum Beispiel der Vorname „Anna“ [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7]. Im relationalen Modell entspricht der Skalar dem Wert, den ein Attribut in einem Tupel annimmt [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7].

## 6. Welche Grundoperationen gibt es in der Relationenalgebra?

*Fundstelle richtig · Ähnlichkeit 0.876 · Claude*

Die Relationenalgebra umfasst laut Vorlesung sechs Grundoperationen:

1. **Projektion:** Auswahl bestimmter Spalten [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8]
2. **Selektion:** Auswahl der Zeilen, die einem Kriterium entsprechen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8]
3. **Kreuzprodukt:** Kombination aller möglichen Zeilenpaare zweier Tabellen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8]
4. **Vereinigung:** Zusammenfassen zweier Tabellen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8]
5. **Differenz:** Vergleich von Tabellen, Ermittlung der Unterschiede [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8]
6. **Umbenennung:** Änderung von Tabellen- oder Attributnamen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8]

Die Relationenalgebra ist eine formale Sprache, mit der sich Abfragen über einem relationalen Schema formulieren lassen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

## 7. Warum leben Datenmodelle länger als Programme?

*Fundstelle richtig · Ähnlichkeit 0.913 · Claude*

Datenmodelle sind langlebiger als Programme, weil Daten auch dann weiterverwendet werden, wenn die Software, mit der sie verarbeitet wurden, ersetzt wird. Daher sollten Daten nicht nur zu einer einzigen Anwendung gehören, sondern allen Programmen zur Verfügung stehen, die sie benötigen. Der Grundsatz lautet: „Daten sind stabil, Funktionen sind es nicht.“ [Grundlegende Definitionen, 00:09:17, Folie 10]

## 8. Was passiert in der Designphase mit dem logischen Modell?

*Fundstelle richtig · Ähnlichkeit 0.872 · Claude*

In der Designphase wird das konzeptuelle Modell in ein **logisches Datenbankschema** überführt. Dabei kommen technische Details hinzu, etwa die Art der Speicherung, erlaubte Feldlängen und Datentypen. Das logische Modell muss den Regeln des gewählten Datenbanksystems entsprechen, meist des relationalen Modells mit Tabellen, Spalten und Schlüsseln [Grundlegende Definitionen, 00:10:27, Folie 12]. Die Designphase entspricht in der UML dem technischen Modell (OOD) [Grundlegende Definitionen, 00:10:27, Folie 12].

Erst im nächsten Schritt wird dieses logische Modell in der Syntax eines konkreten DBMS, z. B. SQL, formuliert. Das Ergebnis ist das physische Datenbankschema [Grundlegende Definitionen, 00:10:27, Folie 12].

## 9. Wer standardisiert SQL?

*Fundstelle richtig · Ähnlichkeit 0.888 · Claude*

SQL wird von einem gemeinsamen Gremium von **ISO und IEC** standardisiert. Nationale Normungsgremien wie **ANSI** oder **DIN** wirken dabei mit [Grundlegende Definitionen, 00:13:44 - 00:14:19, Folie 16].

## 10. Wofür steht die Abkürzung CRUD?

*Fundstelle richtig · Ähnlichkeit 0.879 · Claude*

CRUD steht für **Create** (Datensatz anlegen), **Read** (Datensatz auslesen), **Update** (Datensatz aktualisieren) und **Delete** (Datensatz löschen). Das sind die vier grundlegenden Operationen eines persistenten Speichers. [Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17]

## 11. Wer hat das ER-Modell erfunden und wann?

*Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Das ursprüngliche E/R-Modell wurde **1976 von Peter Chen** vorgestellt. Die Notation heißt deshalb auch Chen-Notation [Datenmodellierung mit ERD, 00:00:57, Folie 3].

Smith ergänzte 1977 die Konzepte Generalisierung und Aggregation [Datenmodellierung mit ERD, 00:00:57, Folie 3]. Später folgten Weiterentwicklungen durch Wong und Katz Ende der 1980er-Jahre [Datenmodellierung mit ERD, 00:00:57, Folie 3].

## 12. Was ist ein Schlüsselkandidat?

*Fundstelle richtig · Ähnlichkeit 0.877 · Claude*

Ein **Schlüsselkandidat** ist ein Attribut oder eine Attributkombination, die einen Datensatz eindeutig identifiziert und damit prinzipiell als Primärschlüssel infrage kommt [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10]. Eine Tabelle hat oft mehrere Schlüsselkandidaten, von denen man genau einen als Primärschlüssel auswählt [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10].

Beispiel: Bei der Entität Mitarbeiter wären sowohl die Mitarbeiternummer als auch der Name eindeutig, in der Praxis wählt man aber die Mitarbeiternummer. Zwei Mitarbeiter könnten denselben Namen haben [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10].

## 13. Wie bildet man eine N:M-Beziehung in Tabellen ab?

*Fundstelle richtig · Ähnlichkeit 0.873 · Claude*

Eine N:M-Beziehung bildet man in relationalen Datenbanken über eine separate Verknüpfungstabelle ab. Diese enthält die Primärschlüssel der beiden beteiligten Tabellen als Fremdschlüssel. Zusammen bilden diese Fremdschlüssel den zusammengesetzten Primärschlüssel der Verknüpfungstabelle. Die Tabelle kann zusätzlich beziehungsspezifische Attribute enthalten, etwa ein Anmelddatum oder eine Rollenbezeichnung [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].

Technisch entspricht eine N:M-Beziehung somit zwei 1:N-Beziehungen zur Verbindungstabelle [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].

Ein Sonderfall ist die reflexive N:M-Beziehung, bei der beide Fremdschlüssel auf dieselbe Tabelle verweisen. Ein Beispiel ist die Tabelle IstChefVon mit den Spalten Vorgesetzter und Untergebener, die auf die Personalnummer der Personaltabelle verweisen. Der Primärschlüssel ist die Kombination dieser beiden Spalten [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

## 14. Was ist eine reflexive Beziehung?

*Fundstelle richtig · Ähnlichkeit 0.863 · Claude*

Eine reflexive Beziehung liegt vor, wenn eine N-zu-M-Beziehung innerhalb derselben Tabelle besteht [Datenmodellierung mit ERD, 00:12:27, Folie 18].

In relationalen Datenbanken braucht man dafür eine eigene Verknüpfungstabelle mit zwei Fremdschlüsseln, die beide auf dieselbe Tabelle verweisen [Datenmodellierung mit ERD, 00:12:27, Folie 18]. Im Beispiel der Vorlesung ist das die Tabelle IstChefVon mit den Spalten Vorgesetzter und Untergebener. Beide verweisen auf die Personalnummer in der Tabelle Personal. Die Kombination aus beiden Spalten bildet den zusammengesetzten Primärschlüssel [Datenmodellierung mit ERD, 00:12:27, Folie 18].

## 15. Woran erkennt man eine schwache Entität?

*Fundstelle richtig · Ähnlichkeit 0.901 · Claude*

Eine schwache Entität erkennt man an drei Merkmalen:

- **Doppelte Umrahmung:** Im Diagramm wird der schwache Entitätstyp durch eine doppelte Umrahmung dargestellt. [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20]
- **Fehlende eigene Identifizierbarkeit:** Sie kann nicht allein durch ihre eigenen Attribute identifiziert werden. [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20]
- **Fremdschlüssel im Primärschlüssel:** Sie benötigt einen Fremdschlüssel, der auf den Primärschlüssel des starken Entitätstyps verweist. Zusammen mit den eigenen Attributen bildet dieser einen zusammengesetzten Primärschlüssel. [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20]

Daraus folgt eine existenzielle Abhängigkeit: Die schwache Entität kann nicht ohne die zugehörige starke Entität existieren. [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20]

## 16. Was ist die Krähenfuß-Notation?

*Fundstelle richtig · Ähnlichkeit 0.871 · Claude*

Die Krähenfuß-Notation ist eine Variante der Martin-Notation, einer weit verbreiteten Werkzeug-Diagrammsprache für das Information Engineering [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22]. Sie stellt Beziehungstypen und Kardinalitäten mit Krähenfüßen dar [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22].

Die Symbole an den Linienenden haben folgende Bedeutung [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23]:

- **Kleiner Kreis:** optional (0)
- **Senkrechter Strich:** genau 1
- **Krähenfuß:** viele

## 17. Was muss in MariaDB erfüllt sein, damit man Tabellen verknüpfen kann?

*Fundstelle richtig · Ähnlichkeit 0.924 · Claude*

In MariaDB müssen für eine Verknüpfung zwischen Tabellen drei Bedingungen erfüllt sein:

1. In der Zieltabelle muss ein Primärschlüssel definiert sein.
2. Die Spalte in der verknüpfenden Quelltabelle muss als Fremdschlüssel ausgewiesen sein.
3. Beide verknüpften Spalten müssen indiziert sein. Nur dann lassen sich Beziehungen effizient herstellen und performant abfragen.

[Datenmodellierung mit ERD, 00:21:53 - 00:23:06, Folie 27]

## 18. Was ist der Unterschied zwischen NO ACTION und RESTRICT?

*Fundstelle richtig · Ähnlichkeit 0.930 · Claude*

**NO ACTION** und **RESTRICT** unterscheiden sich nur im **Zeitpunkt der Prüfung**.

Gemeinsam ist beiden:
- Sie beziehen sich ausschließlich auf Primärschlüssel, die in anderen Tabellen als Fremdschlüssel verwendet werden.
- Sie verhindern Löschen oder Ändern, wenn in der Kindtabelle noch abhängige Datensätze existieren [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].

Der Unterschied:
- **NO ACTION** prüft die referenzielle Integrität erst nach Abschluss der SQL-Anweisung [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].
- **RESTRICT** prüft sofort beim Ausführen der Anweisung [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].

Die Folie fasst es vereinfacht zusammen: Bei NO ACTION wird die Gegenstelle „einfach nicht berücksichtigt“, bei RESTRICT wird etwa ein Löschen verweigert [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].

## 19. Was bewirkt ON UPDATE CASCADE?

*Fundstelle richtig · Ähnlichkeit 0.878 · Claude*

ON UPDATE CASCADE sorgt dafür, dass eine Änderung des Werts in der Elterntabelle automatisch auf alle zugehörigen Fremdschlüsselfelder der Kindtabelle übertragen wird. Die Fremdschlüsselwerte werden also angepasst, damit die Verknüpfung erhalten bleibt [Datenmodellierung mit ERD, 00:23:59, Folie 29].

## 20. Was ist das Ziel der Normalisierung?

*Fundstelle richtig · Ähnlichkeit 0.864 · Claude*

Das Ziel der Normalisierung ist eine Tabellenstruktur, die keine vermeidbaren Redundanzen mehr enthält. Dazu werden Attribute gemäß bestimmter Normalisierungsregeln in mehrere logisch getrennte Relationen aufgeteilt [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Redundanzen sind problematisch, weil Änderungen dann nicht konsistent durchgeführt werden und dadurch veraltete oder widersprüchliche Daten entstehen, also Datenbank-Anomalien. Außerdem belegt doppelte Speicherung unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Die Normalisierung dient also dazu, Redundanzen und damit Anomalien zu vermeiden [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23].

## 21. Wann ist eine Tabelle in der ersten Normalform?

*Fundstelle richtig · Ähnlichkeit 0.893 · Claude*

Eine Tabelle ist in der **ersten Normalform (1NF)**, wenn alle Informationen in ihr atomar vorliegen. Jede Information bekommt also eine eigene Spalte, und jeder Wert steht einzeln in einem Datenfeld. Listen in einer Zelle oder zusammengesetzte Felder sind nicht erlaubt. Ein Beispiel ist die Adresse, die in Straße, Hausnummer, Postleitzahl und Ort aufgeteilt wird [Normalisierung und Normalformen, 00:03:09, Folie 6].

## 22. Was ist eine partielle Abhängigkeit?

*Fundstelle richtig · Ähnlichkeit 0.817 · Claude*

Eine **partielle Abhängigkeit** liegt vor, wenn ein Nicht-Schlüssel-Attribut nur von einem Teil eines zusammengesetzten Primärschlüssels abhängt, nicht vom gesamten Schlüssel. Sie verletzt die **2. Normalform** [Normalisierung und Normalformen, 00:05:43, Folie 9]. Besteht der Primärschlüssel etwa aus zwei Spalten, dürfen die übrigen Spalten nicht nur von einer dieser beiden abhängen [Normalisierung und Normalformen, 00:05:43, Folie 9].

Abhilfe schafft die Zerlegung der Tabelle, sodass jede Information dort liegt, wo sie logisch hingehört. So werden Redundanzen vermieden [Normalisierung und Normalformen, 00:06:04, Folie 10].

## 23. Was versteht man unter einer transitiven Abhängigkeit?

*Fundstelle richtig · Ähnlichkeit 0.870 · Claude*

Eine transitive Abhängigkeit liegt vor, wenn ein Nichtschlüsselattribut nicht direkt vom Primärschlüssel abhängt, sondern über ein anderes Nichtschlüsselattribut. Im Beispiel bestimmt der Kundentyp, ob Name oder Firmenname relevant ist, und nicht die Kundennummer. Diese indirekte Abhängigkeit verletzt die dritte Normalform [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18].

Die Lösung besteht darin, die Tabelle aufzuteilen: Die Tabelle Kunde behält Kundennummer und Adresse, Privatkunde speichert Vorname und Nachname und Geschäftskunde den Firmennamen, jeweils über die Kundennummer verbunden. Dadurch hängt jedes Attribut direkt vom Primärschlüssel ab [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19].

## 24. Warum lagert man Adressen in eine eigene Tabelle aus?

*Fundstelle richtig · Ähnlichkeit 0.862 · Claude*

Adressen werden ausgelagert, weil sie in den Tabellen Kunde und Lieferant doppelt vorkommen und nicht direkt vom Primärschlüssel abhängen. Sie bilden ein eigenes Datenobjekt, und die Mehrfachspeicherung führt zu Redundanz und verletzt die dritte Normalform [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20].

Die Lösung ist eine zentrale Adresstabelle. Kunde und Lieferant verweisen nur noch über eine Adress-ID auf die jeweilige Adresse. So wird jede Adresse nur einmal gespeichert, doppelte Daten werden vermieden, und alle Informationen hängen direkt vom Primärschlüssel ab, wie es die 3NF verlangt [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

## 25. Welche Nachteile hat die Normalisierung?

*Fundstelle richtig · Ähnlichkeit 0.875 · Claude*

Der Hauptnachteil der Normalisierung ist, dass sie zu **mehr Tabellen** führt, die über Primär- und Fremdschlüssel verbunden sind. Dadurch werden **Suchanfragen komplexer**, weil häufig mehrere Tabellen verknüpft werden müssen [Normalisierung und Normalformen, 00:13:07, Folie 23].

Die Vorlesung nennt dafür einen Ausgleich: Die **dritte Normalform** gilt als guter Kompromiss zwischen Konsistenz und Effizienz. Sie belastet die Performance nicht unnötig und ist für die meisten Anwendungen in der Praxis ausreichend [Normalisierung und Normalformen, 00:13:07, Folie 23].

Die Vorteile, also weniger Redundanz und die Vermeidung von Anomalien, stehen dem gegenüber [Normalisierung und Normalformen, 00:00:24, Folie 2].

## 26. Was bedeutet Navigierbarkeit bei einer Assoziation?

*Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Navigierbarkeit legt fest, in welche Richtung eine Assoziation durchlaufen werden kann. Ist eine Assoziation von A nach B navigierbar, kann ein Objekt von A auf Objekte von B zugreifen, aber nicht notwendigerweise umgekehrt [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].

- **Einseitig:** Die Richtung wird durch einen Pfeil dargestellt. Ein zusätzliches X am Pfeilende bedeutet, dass die Gegenrichtung nicht navigierbar ist [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].
- **Beidseitig (bidirektional):** Objekte können in beide Richtungen aufeinander zugreifen [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].

Jeder Zugriff erfolgt über einen Methodenaufruf. Deshalb muss ein A-Objekt eine Referenz auf ein B-Objekt besitzen. Diese Referenz darf auch null sein [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7; Datenmodellierung mit UML, 00:03:20 - 00:04:00, Folie 8].

## 27. Was ist eine Assoziationsklasse?

*Fundstelle richtig · Ähnlichkeit 0.877 · Claude*

Eine Assoziationsklasse dient dazu, eine Assoziation mit eigenen Attributen zu modellieren. Sie verbindet die Objekte zweier Klassen, und ihre Zusatzinformationen gehören zur Verbindung selbst. [Datenmodellierung mit UML, 00:03:59, Folie 9]

Beispiel: Ein Lieferant liefert ein Produkt mit einem individuellen Rabatt, der von der Menge abhängt. Dieser Rabatt gehört weder zum Lieferanten noch zum Produkt, sondern zur Verbindung dazwischen. Deshalb wird er in einer eigenen Klasse hinterlegt, die beide verbindet. [Datenmodellierung mit UML, 00:03:59, Folie 9]

## 28. Wozu braucht man einen Diskriminator bei der Vererbung?

*Fundstelle richtig · Ähnlichkeit 0.891 · Claude*

Ein Diskriminator wird eingesetzt, um Vererbungsstrukturen genauer zu fassen. Er gibt das eindeutige Kriterium an, nach dem die Unterklassen gebildet werden [Datenmodellierung mit UML, 00:05:45, Folie 13].

Im Beispiel werden Angestellte entweder nach der Arbeitszeit (Vollzeitkraft, Teilzeitkraft, Aushilfe) oder nach der Tätigkeit unterschieden [Datenmodellierung mit UML, 00:05:45, Folie 13].

Ohne Diskriminator können sich verschiedene Unterscheidungsmerkmale überlagern. Das führt zu einer fehleranfälligen Mehrfachvererbung. Der Diskriminator verhindert diese Vermischung mehrerer Kriterien [Datenmodellierung mit UML, 00:05:45, Folie 13].

## 29. Was ist der Unterschied zwischen Aggregation und Komposition?

*Fundstelle richtig · Ähnlichkeit 0.900 · Claude*

**Gemeinsamkeit:** Beide beschreiben eine Teil-Ganzes-Beziehung, bei der ein Ganzes aus seinen Teilen besteht [Datenmodellierung mit UML, 00:06:17, Folie 14].

**Aggregation:** Das Teil kann auch ohne das Ganze existieren. Beispiele:
- Übungsgruppe und Student: Ein Student kann Teil einer Übungsgruppe sein, muss es aber nicht [Datenmodellierung mit UML, 00:06:17, Folie 14].
- Auto und Rad: Ein Rad kann einzeln gelagert sein, ohne an einem Auto montiert zu sein [Datenmodellierung mit UML, 00:07:10, Folie 15].

**Komposition:** Das Teil ist zwingend vom Ganzen abhängig. Wird das Ganze gelöscht, wird auch das Teil gelöscht [Datenmodellierung mit UML, 00:06:17, Folie 14]. Beispiele:
- Haus und Raum: Ein Raum kann nicht ohne Haus existieren [Datenmodellierung mit UML, 00:06:17, Folie 14].
- Verzeichnis und Datei: Wird das Verzeichnis gelöscht, werden auch alle enthaltenen Dateien gelöscht [Datenmodellierung mit UML, 00:07:32, Folie 16].

**Kurz gesagt:** Bei der Aggregation ist das Teil unabhängig vom Ganzen, bei der Komposition existiert das Teil nur zusammen mit dem Ganzen.

## 30. Welche Java-Datentypen nutzt man im UML-Klassendiagramm?

*Fundstelle richtig · Ähnlichkeit 0.941 · Claude*

Im UML-Klassendiagramm werden den Attributen typische Java-Datentypen zugewiesen:

- **Primitive Typen:** `byte` (8 Bit), `short` (16 Bit), `int` (32 Bit), `long` (64 Bit), `float` (32 Bit) und `double` (64 Bit). Im Vortrag fällt außerdem `boolean` [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].
- **Wrapper-Klassen:** `java.lang.Byte`, `java.lang.Short`, `java.lang.Integer`, `java.lang.Long`, `java.lang.Float` und `java.lang.Double` [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].
- **Komplexere Typen:** `String`, `Date` und `BigDecimal` [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

Die Typen werden im Diagramm verwendet, damit sich die spätere Umsetzung in Java oder in relationale Datenbanken leichter gestaltet [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

## 31. Wie funktioniert ein Transformer-Modell?

*richtig abgelehnt · Ähnlichkeit 0.817 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind Mengen und Listen [LinADI 1a, 00:09:03 - 00:10:06], der naive Mengenbegriff [LinADI 1a, 00:05:32 - 00:06:33] sowie die Modellierung von Daten in Datenbanken [Grundlegende Definitionen, 00:12:15 - 00:13:17, Folie 14].

## 32. Was ist der Unterschied zwischen TCP und UDP?

*richtig abgelehnt · Ähnlichkeit 0.804 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind der Aufbau eines DBMS [Grundlegende Definitionen, 00:04:11 - 00:05:19, Folie 6] und das relationale Modell mit Tabellen, Tupeln, Attributen und Schlüsseln [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7].

## 33. Wie schreibt man eine for-Schleife in Python?

*richtig abgelehnt · Ähnlichkeit 0.835 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind Normalisierung (1. und 2. Normalform) sowie Schlüsselkandidaten und Primärschlüssel in der Datenmodellierung.

## 34. Wer hat die Fußball-WM 2014 gewonnen?

*richtig abgelehnt · Ähnlichkeit 0.721 · ohne Claude*

Dazu habe ich in den Vorlesungen nichts gefunden.

## 35. Wie berechnet man die Mehrwertsteuer auf eine Rechnung?

*richtig abgelehnt · Ähnlichkeit 0.835 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Die Ausschnitte behandeln Rechnungen nur als Datenstruktur in der Normalisierung, etwa Rechnungsnummer, Rechnungspositionen und Rabatte [Normalisierung und Normalformen, 00:06:57 - 00:07:13, Folie 12], sowie [Normalisierung und Normalformen, 00:08:18 - 00:09:23, Folie 15]. Zur Mehrwertsteuer selbst gibt es dort keine Angaben.

## 36. Was ist ein neuronales Netz?

*richtig abgelehnt · Ähnlichkeit 0.795 · ohne Claude*

Dazu habe ich in den Vorlesungen nichts gefunden.

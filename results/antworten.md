# Antworten auf die Testfragen (testfragen.csv)

## 1. Aus welchen zwei Teilen besteht ein Datenbanksystem?

*stoff · Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Ein Datenbanksystem (DBS) besteht aus zwei Teilen:

1. **Datenbankmanagementsystem (DBMS):** die Verwaltungssoftware, die Daten korrekt speichert, liest, verändert und löscht. Es vermittelt zwischen der Datenbasis und den Programmen bzw. Benutzenden. [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2]

2. **Datenbank (DB):** die Menge der zu verwaltenden Daten, im engeren Sinn auch „Datenbasis“ genannt. [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2]

Die Abbildung auf Folie 3 zeigt, wie die Begriffe Datenbanksystem, Datenbankmanagementsystem und Datenbank zusammenhängen. [Grundlegende Definitionen, 00:01:15 - 00:01:39, Folie 3]

## 2. Welche Aufgaben übernimmt ein Datenbankmanagementsystem?

*stoff · Fundstelle richtig · Ähnlichkeit 0.915 · Claude*

Ein Datenbankmanagementsystem (DBMS) ist die Verwaltungssoftware einer Datenbank. Laut Vorlesung übernimmt es unter anderem folgende Aufgaben:

- **Strukturierte Speicherung:** Es organisiert intern die Speicherung der Daten und legt das Datenbankmodell fest, z. B. das relationale Modell [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Zugriffskontrolle:** Es kontrolliert alle lesenden und schreibenden Zugriffe und sorgt dafür, dass nur zulässige Operationen ausgeführt werden [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Anfragebearbeitung:** Der Compiler/Optimizer analysiert SQL-Anfragen und plant eine möglichst effiziente Ausführungsstrategie. Der Executor führt diese Strategie aus [Grundlegende Definitionen, 00:02:58 - 00:04:11, Folie 6].
- **Verwaltung von Tabellen und Indizes:** Das Zugriffssystem speichert die Daten in Tabellen. Indizes ermöglichen schnellen Zugriff, ohne die gesamte Tabelle durchsuchen zu müssen [Grundlegende Definitionen, 00:04:11 - 00:05:19, Folie 6].
- **Speicherverwaltung:** Der DB-Puffer hält oft genutzte Daten im Arbeitsspeicher bereit. Der Disk-Manager kommuniziert mit der Festplatte bzw. dem Massenspeicher [Grundlegende Definitionen, 00:04:11 - 00:05:19, Folie 6].
- **Protokollierung und Wiederherstellung:** Der Recovery-Manager protokolliert alle Änderungen. Bei Fehlern sorgt er dafür, dass entweder alles gespeichert oder alles zurückgesetzt wird [Grundlegende Definitionen, 00:06:31 - 00:06:41, Folie 6].

Außerdem soll das DBMS einen Großteil der Anforderungen an eine Datenbank sichern. Es bestimmt maßgeblich die Funktionalität und Geschwindigkeit des Systems [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].

## 3. Wofür ist der Recovery-Manager zuständig?

*stoff · Fundstelle richtig · Ähnlichkeit 0.848 · Claude*

Der Recovery-Manager ist dafür zuständig, dass das System nach einem Fehler, etwa einem Stromausfall, wieder in einen korrekten Zustand kommt [Grundlegende Definitionen, 00:05:19, Folie 6]. Dazu protokolliert er alle Änderungen. Wenn etwas schiefläuft, sorgt er dafür, dass entweder alles gespeichert oder alles zurückgesetzt wird [Grundlegende Definitionen, 00:06:31, Folie 6].

## 4. Was macht der Lock-Manager in einem DBMS?

*stoff · Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Der Lock-Manager sorgt dafür, dass mehrere Nutzer oder Programme nicht gleichzeitig dieselben Daten ändern. Dazu vergibt er sogenannte Sperren, um Kollisionen zu vermeiden [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

## 5. Was ist ein Skalarwert?

*stoff · Fundstelle richtig · Ähnlichkeit 0.842 · Claude*

Ein Skalarwert ist ein konkreter, einzelner Wert, den ein Attribut in einem bestimmten Tupel annimmt. Im Folientext steht dazu: „Skalar: Wert – Wert eines Attributes in einem Tupel“. Im Transkript wird das an einem Beispiel erklärt: Ein Skalarwert ist ein einzelner Wert in einem bestimmten Feld, etwa der Vorname „Anna“ [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7].

## 6. Welche Grundoperationen gibt es in der Relationenalgebra?

*stoff · Fundstelle richtig · Ähnlichkeit 0.876 · Claude*

In der Relationenalgebra gibt es sechs Grundoperationen, die ein übliches minimales System auf relationalen Daten bilden [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8]:

1. **Projektion:** Auswahl bestimmter Spalten.
2. **Selektion:** Auswahl der Zeilen, die ein Kriterium erfüllen.
3. **Kreuzprodukt:** Kombination aller möglichen Zeilenpaare aus zwei Tabellen.
4. **Vereinigung:** Zusammenführung zweier Tabellen.
5. **Differenz:** Zeilen, die in der einen Tabelle vorkommen, in der anderen aber nicht.
6. **Umbenennung:** Änderung der Namen von Tabellen oder Attributen.

Die Relationenalgebra ist eine formale Sprache, mit der sich Abfragen über ein relationales Schema formulieren lassen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

## 7. Warum leben Datenmodelle länger als Programme?

*stoff · Fundstelle richtig · Ähnlichkeit 0.913 · Claude*

Datenmodelle sind in der Regel langlebiger als Programme, weil Daten auch dann weiter genutzt werden, wenn die Software, die sie einst verarbeitet hat, ersetzt oder veraltet ist. Man sagt deshalb: „Daten sind stabil, Funktionen sind es nicht“ [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10].

Daraus folgt, dass Daten nicht einer einzelnen IT-Anwendung gehören sollten. Sie sollten allen Anwendungen zur Verfügung stehen, die sie benötigen [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10].

## 8. Was passiert in der Designphase mit dem logischen Modell?

*stoff · Fundstelle richtig · Ähnlichkeit 0.872 · Claude*

In der Designphase wird das konzeptuelle Datenbankschema in ein **logisches Datenbankschema** überführt. Dabei wird das Modell um datentechnische Angaben wie Feldformate, Feldlängen, Datentypen und die Art der Speicherung erweitert [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12].

Das logische Modell muss dabei den Regeln des eingesetzten DBMS folgen, im Regelfall dem relationalen Modell mit Tabellen, Spalten und Schlüsseln [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12]. Die Folie vergleicht diese Phase mit dem technischen Modell im Design der UML (OOD) [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12].

Erst im nächsten Schritt wird das logische Modell in der Syntax des konkreten DBMS, etwa in SQL, formuliert. Das Ergebnis ist das physische Datenbankschema [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12].

## 9. Wer standardisiert SQL?

*stoff · Fundstelle richtig · Ähnlichkeit 0.888 · Claude*

Die Sprache SQL standardisiert ein gemeinsames Gremium von **ISO und IEC**. Nationale Normungsgremien wie **ANSI** oder **DIN** wirken dabei mit [Grundlegende Definitionen, 00:13:44, Folie 16].

## 10. Wofür steht die Abkürzung CRUD?

*stoff · Fundstelle richtig · Ähnlichkeit 0.879 · Claude*

CRUD steht für die vier Grundoperationen eines persistenten Speichers:

- **C**reate: Datensatz anlegen
- **R**ead: Datensatz auslesen
- **U**pdate: Datensatz aktualisieren
- **D**elete: Datensatz löschen

[Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17]

Die Vorlesung erklärt außerdem, dass CRUD-Operationen häufig über eine Persistenz-Schicht umgesetzt werden. Diese Schicht ist in der Software-Architektur ganz unten angesiedelt, und nur dort erfolgt der direkte Zugriff auf die Datenbank [Grundlegende Definitionen, 00:14:55 - 00:15:36, Folie 18].

## 11. Wer hat das ER-Modell erfunden und wann?

*stoff · Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Das ER-Modell wurde **1976 von Peter Chen** vorgestellt. Die klassische Form heißt daher auch Chen-Notation [Datenmodellierung mit ERD, 00:00:57 - 00:01:46, Folie 3].

Später wurde es weiterentwickelt: 1977 führte Smith die Konzepte Generalisierung und Aggregation ein, und Ende der 1980er Jahre folgten Verbesserungen durch Wong und Katz [Datenmodellierung mit ERD, 00:00:57 - 00:01:46, Folie 3].

## 12. Was ist ein Schlüsselkandidat?

*stoff · Fundstelle richtig · Ähnlichkeit 0.877 · Claude*

Ein **Schlüsselkandidat** ist ein Attribut oder eine Attributkombination, die einen Datensatz eindeutig identifiziert. Dadurch ist er grundsätzlich in der Lage, einen Primärschlüssel zu bilden [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10].

Eine Tabelle hat oft mehrere solcher Kandidaten. Man wählt davon genau einen als Primärschlüssel aus [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10]. Ein Schlüssel muss zudem minimal sein, also keine überflüssigen Attribute enthalten [Datenmodellierung mit ERD, 00:03:53 - 00:04:32, Folie 6].

## 13. Wie bildet man eine N:M-Beziehung in Tabellen ab?

*stoff · Fundstelle richtig · Ähnlichkeit 0.873 · Claude*

Eine N:M-Beziehung wird in relationalen Datenbanken über eine **separate Verknüpfungstabelle** abgebildet:

- **Aufbau:** Die Verknüpfungstabelle enthält die Primärschlüssel beider Tabellen R und S, jeweils als Fremdschlüssel [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].
- **Primärschlüssel:** Beide Fremdschlüssel bilden zusammen den zusammengesetzten Primärschlüssel der Verknüpfungstabelle [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].
- **Weitere Attribute:** Die Tabelle kann zusätzlich beziehungsspezifische Attribute enthalten, zum Beispiel ein Anmelddatum oder eine Rollenbezeichnung [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].
- **Minimalform:** Die Verbindungstabelle enthält mindestens nur die beiden Fremdschlüssel [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].
- **Merksatz:** Technisch besteht eine N:M-Beziehung aus zwei 1:N-Beziehungen zur Verbindungstabelle [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].

**Sonderfall reflexive N:M-Beziehung:** Besteht die Beziehung innerhalb derselben Tabelle, verweisen beide Fremdschlüssel der Verknüpfungstabelle auf dieselbe Tabelle. Im Beispiel wird die Beziehung „IstVorgesetzterVon“ durch die Tabelle IstChefVon mit den Spalten Vorgesetzter und Untergebener abgebildet. Beide verweisen auf die Personalnummer der Tabelle Personal, und ihre Kombination bildet den Primärschlüssel [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

## 14. Was ist eine reflexive Beziehung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.863 · Claude*

Eine reflexive Beziehung liegt vor, wenn eine N:M-Beziehung innerhalb derselben Tabelle besteht [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

Da eine N:M-Beziehung in relationalen Datenbanken nur über eine Verbindungstabelle abgebildet werden kann [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14], braucht man auch hier eine eigene Tabelle. Diese enthält zwei Fremdschlüssel, die beide auf dieselbe Tabelle verweisen [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

Beispiel aus der Vorlesung: Die Beziehung „IstVorgesetzterVon“ in der Tabelle Personal wird über die Tabelle „IstChefVon“ mit den Spalten *Vorgesetzter* und *Untergebener* umgesetzt. Beide verweisen auf die Personalnummer in der Tabelle Personal. Der zusammengesetzte Primärschlüssel besteht aus der Kombination von Vorgesetzter und Untergebener [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

## 15. Woran erkennt man eine schwache Entität?

*stoff · Fundstelle richtig · Ähnlichkeit 0.901 · Claude*

Eine schwache Entität erkennt man an zwei Merkmalen:

- **Fehlende eigene Identifizierbarkeit:** Sie lässt sich nicht allein über ihre eigenen Attribute eindeutig identifizieren. Stattdessen benötigt sie einen Fremdschlüssel, der auf den Primärschlüssel der starken Entität verweist. Zusammen mit ihren eigenen Attributen bildet dieser Fremdschlüssel den (zusammengesetzten) Primärschlüssel [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].
- **Existenzielle Abhängigkeit:** Sie kann nicht ohne die zugehörige starke Entität existieren. Die Verbindung ist existenziell notwendig, und die schwache Entität ist logisch und funktional an die starke Entität gebunden [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

Im Diagramm wird die schwache Entität durch eine **doppelte Umrahmung** dargestellt, die starke Entität dagegen einfach [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

Zum Verständnis lässt sich die Beziehung mit der Komposition aus der Objektorientierung vergleichen: Ein Teil existiert nur zusammen mit seinem Ganzen. Ebenso passt der Vergleich mit einer Vererbungshierarchie, bei der die Unterklasse ohne die Oberklasse keinen Sinn ergibt [Datenmodellierung mit ERD, 00:17:35 - 00:17:55, Folie 20].

## 16. Was ist die Krähenfuß-Notation?

*stoff · Fundstelle richtig · Ähnlichkeit 0.871 · Claude*

Die Krähenfuß-Notation ist die Martin-Notation. Sie ist weit verbreitet im Bereich Information Engineering und dient dazu, Beziehungstypen und Kardinalitäten grafisch darzustellen [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22].

Die Kardinalitäten werden über Symbole an den Linienenden angegeben:
- **Kleiner Kreis:** optional (null möglich)
- **Senkrechter Strich:** genau 1
- **Krähenfuß:** beliebig viele ("bei viele") [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23]

Die Notation ist also besonders übersichtlich, weil sich die Kardinalität direkt an den Linienenden ablesen lässt.

## 17. Was muss in MariaDB erfüllt sein, damit man Tabellen verknüpfen kann?

*stoff · Fundstelle richtig · Ähnlichkeit 0.924 · Claude*

In MariaDB müssen drei Voraussetzungen erfüllt sein:

1. **Primärschlüssel in der Zieltabelle:** Die Tabelle, auf die verwiesen wird, braucht einen Primärschlüssel. [Datenmodellierung mit ERD, 00:21:53, Folie 27]
2. **Fremdschlüssel in der Quelltabelle:** Die verknüpfende Spalte in der Quelltabelle muss als Fremdschlüssel ausgewiesen sein. [Datenmodellierung mit ERD, 00:21:53, Folie 27]
3. **Indizierte Spalten:** Beide miteinander verknüpften Spalten müssen indiziert sein. Nur dann lassen sich Beziehungen effizient herstellen und performant abfragen. [Datenmodellierung mit ERD, 00:21:53, Folie 27]

Im Designer von phpMyAdmin lässt sich die Verknüpfung danach über „Erzeuge Verknüpfung“ anlegen. [Datenmodellierung mit ERD, 00:21:53, Folie 27]

## 18. Was ist der Unterschied zwischen NO ACTION und RESTRICT?

*stoff · Fundstelle richtig · Ähnlichkeit 0.930 · Claude*

Beide Optionen beziehen sich nur auf Primärschlüssel, die in anderen Tabellen als Fremdschlüssel verwendet werden. Sie verhindern in beiden Fällen, dass ein Datensatz in der Elterntabelle gelöscht oder geändert wird, auf den in der Kindtabelle noch verwiesen wird [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].

Der Unterschied liegt im **Zeitpunkt der Prüfung**:

- **NO ACTION:** Die referenzielle Integrität wird erst nach Abschluss der SQL-Anweisung geprüft [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].
- **RESTRICT:** Die Prüfung erfolgt unmittelbar beim Ausführen der Anweisung [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].

Die Folie fasst das vereinfacht zusammen: Bei NO ACTION wird die Gegenstelle „einfach nicht berücksichtigt“, bei RESTRICT wird zum Beispiel ein Löschen verweigert [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].

## 19. Was bewirkt ON UPDATE CASCADE?

*stoff · Fundstelle richtig · Ähnlichkeit 0.878 · Claude*

**ON UPDATE CASCADE** sorgt dafür, dass sich Änderungen am Schlüsselwert der Elterntabelle automatisch in der Kindtabelle fortsetzen. Ändert sich der Inhalt eines Feldes der Elterntabelle, das in der Kindtabelle als Fremdschlüssel definiert ist, werden die Fremdschlüsselwerte in der Kindtabelle ebenfalls angepasst [Datenmodellierung mit ERD, 00:23:59 - 00:24:38, Folie 29].

Die Option gehört zu ON UPDATE, das festlegt, was passieren soll, wenn sich der Wert eines Primärschlüssels in der Elterntabelle ändert [Datenmodellierung mit ERD, 00:23:06 - 00:23:58, Folie 28]. Dadurch bleiben die Verweise konsistent und die referenzielle Integrität ist gewahrt.

## 20. Was ist das Ziel der Normalisierung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.864 · Claude*

Das Ziel der Normalisierung ist eine Tabellenstruktur, die **keine vermeidbaren Redundanzen** mehr enthält. Dazu werden Attribute gemäß festen Normalisierungsregeln auf mehrere Relationen verteilt [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Damit sollen zwei Probleme vermieden werden:

- **Datenbank-Anomalien:** Werden mehrfach gespeicherte Daten bei Änderungen nicht vollständig angepasst, werden sie veraltet oder widersprüchlich [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].
- **Unnötiger Speicherverbrauch:** Doppelte Speicherung belegt Speicherplatz ohne Nutzen [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Die Normalisierung hat allerdings einen Preis: Es entstehen mehr Tabellen, die über Primär- und Fremdschlüssel verbunden sind, wodurch Abfragen komplexer werden [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23]. Die dritte Normalform gilt dabei als guter Kompromiss zwischen Konsistenz und Performance [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23].

## 21. Wann ist eine Tabelle in der ersten Normalform?

*stoff · Fundstelle richtig · Ähnlichkeit 0.893 · Claude*

Eine Tabelle ist in der **ersten Normalform (1NF)**, wenn alle Informationen atomar vorliegen. Jeder Wert steht einzeln in einem Datenfeld, und jede Information bekommt ihre eigene Spalte [Normalisierung und Normalformen, 00:03:09 - 00:03:36, Folie 6].

Konkret heißt das:
- **Keine Listen in einer Zelle.**
- **Keine zusammengesetzten Felder.** Die Kundenanschrift wird etwa in Straße, Hausnummer, Postleitzahl und Ort aufgeteilt [Normalisierung und Normalformen, 00:04:29 - 00:05:44, Folie 8].
- Der Name wird in Vorname und Nachname getrennt [Normalisierung und Normalformen, 00:04:29 - 00:05:44, Folie 8].

Jede Spalte enthält dann genau eine unteilbare Informationseinheit. Die 1NF ist die Grundlage für die nächsten Normalformen, etwa die 2NF [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9].

## 22. Was ist eine partielle Abhängigkeit?

*stoff · Fundstelle richtig · Ähnlichkeit 0.817 · Claude*

Eine **partielle Abhängigkeit** liegt vor, wenn ein Nicht-Schlüssel-Attribut nur von einem Teil eines zusammengesetzten Primärschlüssels abhängt, nicht vom gesamten Schlüssel. Sie verletzt die zweite Normalform. [Normalisierung und Normalformen, 00:06:04 - 00:06:37, Folie 10]

Beispiel: Besteht der Primärschlüssel aus zwei Spalten, dürfen die übrigen Spalten nicht nur von einer dieser beiden Spalten abhängen. [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]

Wenn eine solche Abhängigkeit besteht, muss die Tabelle weiter zerlegt werden. So liegt jede Information dort, wo sie logisch hingehört, und Redundanzen werden vermieden. [Normalisierung und Normalformen, 00:06:04 - 00:06:37, Folie 10]

## 23. Was versteht man unter einer transitiven Abhängigkeit?

*stoff · Fundstelle richtig · Ähnlichkeit 0.870 · Claude*

Eine **transitive Abhängigkeit** liegt vor, wenn ein Nichtschlüsselattribut nicht direkt vom Primärschlüssel abhängt, sondern über ein anderes Nichtschlüsselattribut. Die Vorlesung nennt das eine „indirekte Abhängigkeit“, und sie verletzt die dritte Normalform [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18].

**Beispiel Kunde:** Ob ein Name oder ein Firmenname eingetragen wird, hängt vom Kundentyp ab und nicht von der Kundennummer. Der Kundentyp bestimmt, welches Attribut relevant ist. Die anderen Werte bleiben NULL [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18].

**Lösung:** Die Abhängigkeit wird aufgelöst, indem man die Tabelle Kunde (Kundennummer, Adresse) behält und die Tabellen Privatkunde (Vorname, Nachname) und Geschäftskunde (Firmenname) jeweils über die Kundennummer verbindet. Dann hängt jedes Attribut direkt vom Primärschlüssel ab [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19].

**Weiteres Beispiel Adressen:** Straße, Hausnummer, PLZ und Ort bilden ein eigenes Datenobjekt. Sie hängen nicht direkt vom Primärschlüssel ab und tauchen bei Kunden und Lieferanten doppelt auf, was ebenfalls zur Verletzung der dritten Normalform führt [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20].

## 24. Warum lagert man Adressen in eine eigene Tabelle aus?

*stoff · Fundstelle richtig · Ähnlichkeit 0.862 · Claude*

Adressen werden in eine eigene Tabelle ausgelagert, um **Redundanzen zu vermeiden** und die **dritte Normalform** zu erfüllen.

- **Abhängigkeit vom falschen Schlüssel:** Straße, Hausnummer, PLZ und Ort hängen nicht direkt vom Primärschlüssel der Kunden- bzw. Lieferantentabelle ab, sondern bilden ein eigenes Datenobjekt. Sie tauchen zudem mehrfach auf, was zu Redundanz und einer Verletzung der 3NF führt [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20].

- **Risiko von Anomalien:** Ändert sich eine mehrfach gespeicherte Adresse, müssen alle Vorkommen angepasst werden. Passiert das nicht vollständig, entstehen veraltete oder widersprüchliche Daten. Doppelte Speicherung belegt außerdem unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

- **Lösung:** Eine zentrale Adress-Tabelle speichert jede Adresse nur einmal. Kunde und Lieferant verweisen nur noch über eine Adress-ID darauf. So hängen alle Informationen direkt vom Primärschlüssel ab [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

- **Weiterführende Optimierung:** Da PLZ und Ort in fester Beziehung stehen, könnte man in der Adresstabelle nur die PLZ speichern und den Ort in einer separaten PLZ-Ort-Tabelle verwalten. Das geht über die klassische 3NF hinaus, kann aber bei sehr großen Datenmengen sinnvoll sein [Normalisierung und Normalformen, 00:12:37 - 00:13:07, Folie 22].

## 25. Welche Nachteile hat die Normalisierung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.875 · Claude*

Die Vorlesung nennt einen Nachteil der Normalisierung: Sie führt zu mehr Tabellen, die über Primär- und Fremdschlüssel verbunden sind. Dadurch werden Abfragen komplexer, weil sich die Daten für eine Suchanfrage aus mehreren Tabellen zusammensetzen müssen [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23].

Als Gegengewicht nennt die Vorlesung die dritte Normalform. Sie gilt als guter Kompromiss, weil sie Konsistenz und Effizienz gewährleistet, ohne die Performance unnötig zu belasten. Für die meisten Anwendungen sei sie ausreichend [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23]. Laut Folie 17 bietet die 3NF außerdem genügend Performance für SQL-Abfragen [Normalisierung und Normalformen, 00:10:08 - 00:10:43, Folie 17].

Welche weiteren Nachteile es gibt, wird in den Ausschnitten nicht behandelt.

## 26. Was bedeutet Navigierbarkeit bei einer Assoziation?

*stoff · Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Navigierbarkeit legt fest, in welche Richtung eine Assoziation durchlaufen werden kann [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Ist eine Assoziation von A nach B navigierbar, kann ein A-Objekt auf B-Objekte zugreifen, aber nicht notwendigerweise umgekehrt.

- **Einseitig navigierbar:** Der Pfeil zeigt in Richtung des Zugriffs.
- **Beidseitig navigierbar (bidirektional):** Die Assoziation ist in beide Richtungen durchlaufbar.
- **Unspezifiziert:** Ohne Pfeilangabe ist nichts über die Richtung ausgesagt.

Jede Navigierbarkeit setzt voraus, dass ein Objekt eine Referenz auf das andere besitzt, denn jeder Zugriff erfolgt über einen Methodenaufruf [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Diese Referenz muss nicht immer belegt sein, sie kann auch null sein. Die Kenntnis des anderen Objekts ist damit bereits realisiert. Ein Beispiel: „Jedes Tier hat einen Namen“ bedeutet, dass jedes Tier-Objekt bei seiner Erstellung eine Referenz „name“ auf ein String-Objekt besitzt [Datenmodellierung mit UML, 00:03:20 - 00:04:00, Folie 8].

## 27. Was ist eine Assoziationsklasse?

*stoff · Fundstelle richtig · Ähnlichkeit 0.877 · Claude*

Eine **Assoziationsklasse** ist eine eigene Klasse, die eine Assoziation mit Attributen beschreibt. [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9]

Eine Assoziation besteht dabei nicht nur aus Referenzen zwischen Objekten von Klasse1 und Klasse2. Sie hat auch eigene Eigenschaften, also eigene Attribute, die in der Assoziationsklasse gespeichert werden. [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9]

Beispiel: Ein Lieferant liefert ein Produkt mit einem mengenabhängigen individuellen Rabatt. Der Rabatt gehört weder zum Lieferanten noch zum Produkt, sondern zur Verbindung zwischen beiden. Deshalb modelliert man ihn in einer eigenen Klasse, die Lieferant und Produkt verbindet. [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9]

## 28. Wozu braucht man einen Diskriminator bei der Vererbung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.891 · Claude*

Ein Diskriminator wird eingesetzt, um Vererbungsstrukturen genauer zu fassen. Er gibt an, nach welchem eindeutigen Kriterium die Unterklassen gebildet werden [Datenmodellierung mit UML, 00:05:45 - 00:06:17, Folie 13].

Der Zweck ist, dass sich verschiedene Unterscheidungsmerkmale nicht überlagern. Werden mehrere Kriterien vermischt, entsteht leicht eine Mehrfachvererbung, die fehleranfällig ist [Datenmodellierung mit UML, 00:05:45 - 00:06:17, Folie 13].

Beispiel aus der Vorlesung: Angestellte können einmal nach der Arbeitszeit (Vollzeitkraft, Teilzeitkraft, Aushilfe) und einmal nach der Tätigkeit unterschieden werden. Der Diskriminator legt fest, welches dieser Kriterien gerade gilt [Datenmodellierung mit UML, 00:05:45 - 00:06:17, Folie 13].

## 29. Was ist der Unterschied zwischen Aggregation und Komposition?

*stoff · Fundstelle richtig · Ähnlichkeit 0.900 · Claude*

**Gemeinsamkeit:** Aggregation und Komposition beschreiben beide eine Teil-Ganzes-Beziehung [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14].

**Aggregation:** Das Teil kann auch ohne das Ganze existieren [UML, 00:06:17 - 00:07:10, Folie 14].
- Student und Übungsgruppe: Ein Student kann Teil einer Übungsgruppe sein, aber auch ohne sie existieren [UML, 00:06:17 - 00:07:10, Folie 14].
- Dreieck und Punkt: Ein Dreieck besteht aus genau 3 Punkten, ein Punkt kann aber auch ohne Dreieck existieren [UML, 00:07:10 - 00:07:28, Folie 15].

**Komposition:** Das Teil ist zwingend vom Ganzen abhängig. Wird das Ganze gelöscht, wird auch das Teil gelöscht [UML, 00:06:17 - 00:07:10, Folie 14].
- Haus und Raum: Ein Raum kann nicht ohne Haus existieren [UML, 00:06:17 - 00:07:10, Folie 14].
- Verzeichnis und Datei: Dateien existieren nur innerhalb eines Verzeichnisses. Wird das Verzeichnis gelöscht, werden auch alle enthaltenen Dateien gelöscht [UML, 00:07:32 - 00:07:56, Folie 16].

**Kurz gesagt:** Bei der Aggregation ist das Teil unabhängig vom Ganzen, bei der Komposition ist es davon abhängig. Die Komposition wird durch eine ausgefüllte Raute dargestellt [UML, 00:07:32 - 00:07:56, Folie 16].

## 30. Welche Java-Datentypen nutzt man im UML-Klassendiagramm?

*stoff · Fundstelle richtig · Ähnlichkeit 0.941 · Claude*

Im UML-Klassendiagramm werden den Attributen typische Java-Datentypen zugewiesen. Man unterscheidet drei Gruppen:

**Primitive Datentypen:**
- `byte` (8 Bit), `short` (16 Bit), `int` (32 Bit), `long` (64 Bit)
- `float` (32 Bit, Gleitkomma), `double` (64 Bit, Gleitkomma nach IEEE 754)
- Außerdem wird `boolean` genannt [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

**Wrapper-Klassen** zu den primitiven Typen, z. B. `java.lang.Integer` oder `java.lang.Double` [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

**Komplexere Typen:** `String`, `Date` und `BigDecimal` [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3; Transkript im selben Abschnitt].

Die Typen werden im Diagramm angegeben, damit sich die spätere Umsetzung in Java oder in einer relationalen Datenbank einfacher gestaltet [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

## 31. Wie funktioniert ein Transformer-Modell?

*fremd · richtig abgelehnt · Ähnlichkeit 0.817 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Die Ausschnitte behandeln Datenbankmodellierung (konzeptuelles, logisches und physisches Schema), den Aufbau eines DBMS und die Mengenlehre.

## 32. Was ist der Unterschied zwischen TCP und UDP?

*fremd · richtig abgelehnt · Ähnlichkeit 0.787 · ohne Claude*

Dazu habe ich in den Vorlesungen nichts gefunden.

## 33. Wie schreibt man eine for-Schleife in Python?

*fremd · richtig abgelehnt · Ähnlichkeit 0.820 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Die Ausschnitte behandeln Mengen (Vereinigung, Schnitt, Differenzmenge) und Zahlenmengen wie die ganzen und reellen Zahlen.

## 34. Wer hat die Fußball-WM 2014 gewonnen?

*fremd · richtig abgelehnt · Ähnlichkeit 0.721 · ohne Claude*

Dazu habe ich in den Vorlesungen nichts gefunden.

## 35. Wie berechnet man die Mehrwertsteuer auf eine Rechnung?

*fremd · richtig abgelehnt · Ähnlichkeit 0.835 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Die Ausschnitte behandeln Rechnungen nur als Datenstruktur bei der Normalisierung (Rechnungsnummer, Rechnungsdatum, Kundennummer, Rechnungspositionen [Normalisierung und Normalformen, 00:06:57 - 00:07:13, Folie 12] und [Normalisierung und Normalformen, 00:08:18 - 00:09:23, Folie 15]) sowie Grundlagen zu Zahlen, Rechenoperationen und Mengen [LinADI 1a, 00:17:02 - 00:18:02] und [LinADI 1b, 00:00:00 - 00:01:01].

## 36. Was ist ein neuronales Netz?

*fremd · richtig abgelehnt · Ähnlichkeit 0.789 · ohne Claude*

Dazu habe ich in den Vorlesungen nichts gefunden.

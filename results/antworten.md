# Antworten auf die Testfragen (testfragen.csv)

## 1. Aus welchen zwei Teilen besteht ein Datenbanksystem?

*stoff · Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Ein Datenbanksystem besteht aus zwei Teilen:

1. **Dem Datenbankmanagementsystem (DBMS)**, also der Verwaltungssoftware [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].
2. **Der Datenbank (DB)**, also der Menge der zu verwaltenden Daten, auch „Datenbasis“ genannt [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].

Das DBMS vermittelt zwischen der Datenbasis und den Programmen bzw. Benutzenden und sorgt dafür, dass Daten korrekt gespeichert, gelesen, verändert oder gelöscht werden [Grundlegende Definitionen, 00:01:15 - 00:01:39, Folie 3].

## 2. Welche Aufgaben übernimmt ein Datenbankmanagementsystem?

*stoff · Fundstelle richtig · Ähnlichkeit 0.915 · Claude*

Ein Datenbankmanagementsystem (DBMS) ist die Verwaltungssoftware eines Datenbanksystems. Seine Aufgaben sind:

- **Strukturierte Speicherung:** Es organisiert intern die Speicherung der Daten [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Zugriffskontrolle:** Es kontrolliert alle lesenden und schreibenden Zugriffe auf die Datenbank [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Festlegung des Datenbankmodells:** Es legt das zugrunde liegende Modell fest, etwa das relationale Modell [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Sicherung der Anforderungen:** Es hat einen Großteil der Anforderungen an eine Datenbank zu sichern [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Transaktionsverwaltung und Wiederherstellung:** Der Recovery-Manager protokolliert alle Änderungen, sodass entweder alles gespeichert oder bei Fehlern alles zurückgesetzt wird [Grundlegende Definitionen, 00:06:31 - 00:06:41, Folie 6].

Außerdem bestimmt das DBMS maßgeblich Funktionalität und Geschwindigkeit des Systems [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5]. Zur Verarbeitung von SQL-Anfragen gehören der Compiler/Optimierer, der die effizienteste Ausführungsstrategie plant, und der Executor, der diese ausführt [Grundlegende Definitionen, 00:02:58 - 00:04:11, Folie 6].

Zu den verwandten Themen in den Ausschnitten gehören außerdem der Lock-Manager, der Datenbankpuffer und der Disk-Manager (Zugriffssystem, Tabellen und Indizes) [Grundlegende Definitionen, 00:04:11 - 00:05:19, Folie 6].

## 3. Wofür ist der Recovery-Manager zuständig?

*stoff · Fundstelle richtig · Ähnlichkeit 0.848 · Claude*

Der Recovery-Manager ist dafür zuständig, dass das System nach einem Fehler, etwa einem Stromausfall, wieder in einen korrekten Zustand zurückkehrt. Er protokolliert alle Änderungen und sorgt dafür, dass entweder alles gespeichert oder alles zurückgesetzt wird, falls etwas schiefläuft [Grundlegende Definitionen, 00:06:31 - 00:06:41, Folie 6]. Er arbeitet damit eng mit dem Transaktionsmanager zusammen, der sicherstellt, dass zusammenhängende Befehle vollständig und korrekt ausgeführt werden. Wenn nur ein Teil der Befehle funktioniert hat, wird alles rückgängig gemacht [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

## 4. Was macht der Lock-Manager in einem DBMS?

*stoff · Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Der Lock-Manager sorgt dafür, dass mehrere Nutzer oder Programme nicht gleichzeitig dieselben Daten ändern. Dazu vergibt er Sperren, um Kollisionen zu vermeiden [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

Er gehört zusammen mit dem Transaktionsmanager zu den Zusatzmodulen im DBMS-Aufbau. Während der Transaktionsmanager überwacht, dass zusammenhängende Befehle vollständig und korrekt ausgeführt werden, verhindert der Lock-Manager gleichzeitige Änderungskonflikte [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

## 5. Was ist ein Skalarwert?

*stoff · Fundstelle richtig · Ähnlichkeit 0.842 · Claude*

Ein Skalarwert ist ein konkreter, einzelner Wert in einem bestimmten Feld eines Tupels, also der Wert eines Attributs in einer Zeile. Als Beispiel wird der Vorname „Anna“ genannt [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7]. Im Folientext wird der Skalarwert als „Wert eines Attributes in einem Tupel“ beschrieben [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7].

Zum Wertebereich: Der Wertebereich legt fest, welche Art von Werten ein Attribut annehmen darf, etwa Zahlen, Texte oder Datumsangaben. Der Skalarwert ist dann der konkrete Eintrag innerhalb dieses Bereichs [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7].

## 6. Welche Grundoperationen gibt es in der Relationenalgebra?

*stoff · Fundstelle richtig · Ähnlichkeit 0.876 · Claude*

In der Relationenalgebra gibt es sechs Grundoperationen, die ein übliches minimales System bilden [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8]:

- **Projektion**: Auswahl bestimmter Spalten einer Tabelle [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].
- **Selektion**: Auswahl der Zeilen, die einem Kriterium entsprechen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].
- **Kreuzprodukt**: Kombination aller möglichen Zeilenkombinationen zweier Tabellen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].
- **Vereinigung**: Zusammenfassung zweier Tabellen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].
- **Differenz**: Vergleich zweier Tabellen, bei dem Zeilen der einen Tabelle entfernt werden, die in der anderen vorkommen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].
- **Umbenennung**: Änderung der Namen von Tabellen oder Attributen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

Die Vorlesungsausschnitte erklären die Operationen nur kurz. Die genaue formale Definition der Differenz und der Vereinigung, also welche Voraussetzungen die Tabellen erfüllen müssen, wird in den Ausschnitten nicht behandelt.

## 7. Warum leben Datenmodelle länger als Programme?

*stoff · Fundstelle richtig · Ähnlichkeit 0.913 · Claude*

Datenmodelle leben in der Regel länger als Programme, weil Daten auch dann weiter genutzt werden, wenn die Software, die sie einst verarbeitet hat, ersetzt wird. Deshalb sollten Daten grundsätzlich allen Anwendungen zur Verfügung stehen, die sie benötigen, und nicht nur einer bestimmten IT-Anwendung gehören. Man sagt daher: „Daten sind stabil, Funktionen sind es nicht.“ [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10]

Dazu passt auch der Zweck der Datenmodellierung: Sie dient der eindeutigen Spezifikation der Objekte, ihrer Attribute und Zusammenhänge in einem Informationssystem, woraus letztlich einsatzfähige Datenbestände entstehen. [Grundlegende Definitionen, 00:08:37 - 00:09:18, Folie 9]

## 8. Was passiert in der Designphase mit dem logischen Modell?

*stoff · Fundstelle richtig · Ähnlichkeit 0.872 · Claude*

In der Designphase wird das konzeptuelle Modell in ein logisches Datenbankmodell überführt. Dabei kommen technische Details hinzu, etwa wie die Daten gespeichert werden, welche Feldlängen erlaubt sind und welche Datentypen verwendet werden [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12]. Das logische Modell muss den Regeln des gewählten Datenbankmodells entsprechen, in der Regel dem relationalen Modell mit Tabellen, Spalten und Schlüsseln [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12]. Diese Phase wird auch Designphase genannt [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12].

Im Vergleich zur UML entspricht sie dem technischen Modell der Design-Phase (OOD) [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12].

Erst im dritten Schritt wird das logische Modell mit einem konkreten Datenbanksystem umgesetzt, etwa in SQL, und ergibt das physische Datenbankschema [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12].

## 9. Wer standardisiert SQL?

*stoff · Fundstelle richtig · Ähnlichkeit 0.888 · Claude*

Die Sprache SQL wird von einem gemeinsamen Gremium von ISO und IEC standardisiert, unter Mitwirkung nationaler Normungsgremien wie ANSI oder DIN [Grundlegende Definitionen, 00:13:44 - 00:14:19, Folie 16]. Im Transkript wird dieses Gremium als „internationales Gremium, darunter die ISO und die DIN“ beschrieben, wobei die Folie die genaue Zusammensetzung angibt [Grundlegende Definitionen, 00:13:44 - 00:14:19, Folie 16].

Die Standardisierung soll dazu führen, dass Anwendungen möglichst unabhängig vom eingesetzten DBMS sind. Fast alle gängigen Datenbanksysteme unterstützen SQL, allerdings in unterschiedlichem Umfang und mit leicht voneinander abweichenden Dialekten [Grundlegende Definitionen, 00:13:44 - 00:14:19, Folie 16].

## 10. Wofür steht die Abkürzung CRUD?

*stoff · Fundstelle richtig · Ähnlichkeit 0.879 · Claude*

CRUD steht für die vier grundlegenden Operationen persistenter Speicher: **C**reate, **R**ead, **U**pdate und **D**elete. Create bedeutet das Anlegen eines Datensatzes, Read das Auslesen, Update das Aktualisieren und Delete das Löschen [Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17].

Häufig werden diese Operationen über eine Persistenz-Schicht umgesetzt, die die relationale Repräsentation der Informationen auf eine objektorientierte Ebene hebt [Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17]. Alle CRUD-Aktionen starten in der Benutzungsoberfläche, durchlaufen die logischen Ebenen der Anwendung und werden schließlich in der Persistenz-Schicht tatsächlich ausgeführt, da nur dort der direkte Datenbankzugriff erfolgt [Grundlegende Definitionen, 00:14:55 - 00:15:36, Folie 18].

## 11. Wer hat das ER-Modell erfunden und wann?

*stoff · Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Das ursprüngliche E/R-Modell wurde 1976 von Peter Chen vorgestellt; man spricht hier auch von der Chen-Notation [Datenmodellierung mit ERD, 00:00:57 - 00:01:46, Folie 3]. Die Beschreibungsmittel für Generalisierung und Aggregation wurden 1977 von Smith eingeführt, und Ende der 1980er Jahre folgten Weiterentwicklungen durch Wong und Katz [Datenmodellierung mit ERD, 00:00:57 - 00:01:46, Folie 3].

## 12. Was ist ein Schlüsselkandidat?

*stoff · Fundstelle richtig · Ähnlichkeit 0.876 · Claude*

Ein Schlüsselkandidat ist ein Attribut oder eine Attributkombination, die einen Datensatz eindeutig identifiziert. Er ist grundsätzlich geeignet, einen Primärschlüssel zu bilden. In einer Tabelle gibt es oft mehrere Schlüsselkandidaten, von denen einer als Primärschlüssel gewählt wird [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10].

Beispiel: In der Entität Mitarbeiter sind sowohl die Mitarbeiternummer als auch die Kombination aus Namen mögliche Schlüsselkandidaten. In der Praxis wählt man die Mitarbeiternummer als Primärschlüssel, weil zwei Mitarbeiter denselben Namen tragen können [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10].

Ein Primärschlüssel ist dabei eine minimale, eindeutige Attributkombination, und man legt sich auf genau einen fest [Datenmodellierung mit ERD, 00:03:53 - 00:04:32, Folie 6].

## 13. Wie bildet man eine N:M-Beziehung in Tabellen ab?

*stoff · Fundstelle richtig · Ähnlichkeit 0.873 · Claude*

Eine N:M-Beziehung lässt sich in relationalen Datenbanken nicht direkt abbilden. Sie wird über eine separate Verbindungstabelle (Verknüpfungsrelation) realisiert [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14]. Diese Tabelle enthält als Fremdschlüssel die Primärschlüssel der beiden beteiligten Tabellen R und S [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17]. Beide Fremdschlüssel zusammen bilden den zusammengesetzten Primärschlüssel der Verbindungstabelle [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14]. Die Verbindungstabelle kann zusätzlich beziehungsspezifische Attribute enthalten, etwa ein Anmelddatum oder eine Rollenbezeichnung [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].

Ein Sonderfall ist die reflexive N:M-Beziehung, bei der eine Tabelle mit sich selbst in Beziehung steht. Hier enthält die Verbindungstabelle zwei Fremdschlüssel, die beide auf dieselbe Tabelle verweisen, wie im Beispiel der Tabelle IstChefVon mit Vorgesetzter und Untergebener [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

Die Vorlesungsausschnitte gehen nicht darauf ein, wie die Verbindungstabelle konkret per SQL definiert wird.

## 14. Was ist eine reflexive Beziehung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.863 · Claude*

Eine reflexive Beziehung liegt vor, wenn eine N:M-Beziehung innerhalb derselben Tabelle besteht. In relationalen Datenbanken wird sie über eine eigene Verknüpfungstabelle modelliert, die zwei Fremdschlüssel enthält, die beide auf dieselbe Tabelle verweisen. [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18]

Als Beispiel dient die Beziehung „IstVorgesetzterVon“ in der Tabelle Personal: Die Tabelle IstChefVon enthält die Spalten Vorgesetzter und Untergebener, die beide als Fremdschlüssel auf die Personalnummer verweisen. Der zusammengesetzte Primärschlüssel dieser Tabelle besteht aus der Kombination von Vorgesetzter und Untergebener. [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18]

Allgemein gilt für N:M-Beziehungen, dass sie nur über eine Verbindungstabelle realisiert werden können, deren Primärschlüssel aus den beiden Fremdschlüsseln gebildet wird. [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14]

## 15. Woran erkennt man eine schwache Entität?

*stoff · Fundstelle richtig · Ähnlichkeit 0.901 · Claude*

Eine schwache Entität erkennt man daran, dass sie nicht allein durch ihre eigenen Attribute identifiziert werden kann. Sie benötigt einen Fremdschlüssel, der auf den Primärschlüssel der starken Entität verweist, und bildet gemeinsam mit diesem und den eigenen Attributen einen zusammengesetzten Primärschlüssel [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

Im ER-Diagramm wird sie durch eine doppelte Umrahmung dargestellt. Die Verbindung zur starken Entität ist existenziell notwendig: Die schwache Entität kann ohne die zugehörige starke Entität nicht existieren [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

Dieses Verhältnis ähnelt der Komposition in der objektorientierten Modellierung, bei der ein Teil nur zusammen mit seinem Ganzen bestehen kann, oder einer Vererbungshierarchie, bei der die Unterklasse ohne die Oberklasse keinen Sinn ergibt [Datenmodellierung mit ERD, 00:17:35 - 00:17:55, Folie 20].

## 16. Was ist die Krähenfuß-Notation?

*stoff · Fundstelle richtig · Ähnlichkeit 0.872 · Claude*

Die Krähenfuß-Notation ist eine Notation zur Darstellung von Datenmodellen in Entity-Relationship-Diagrammen. Sie wird auch als Martin-Notation bezeichnet und ist weit verbreitet im Bereich des Information Engineering [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22].

Sie verwendet spezielle grafische Elemente zur Darstellung von Kardinalitäten: Ein kleiner Kreis steht für „optional", ein senkrechter Strich für „genau 1" und ein Krähenfuß für „viele" [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23]. Beziehungstypen und Kardinalitäten werden damit visuell am Ende der Verbindungslinien zwischen den Entitäten dargestellt.

Die Vorlesung nennt die Krähenfuß-Notation als eine von mehreren Alternativen zur Chen-Notation, neben UML-Klassendiagrammen, IDEF1X, der Bachman-Notation und der Min-Max-Notation [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22]. Zu Details der Krähenfuß-Darstellung, etwa der genauen Symbolik an den Linienenden, enthalten die Ausschnitte nur den oben genannten Überblick.

## 17. Was muss in MariaDB erfüllt sein, damit man Tabellen verknüpfen kann?

*stoff · Fundstelle richtig · Ähnlichkeit 0.924 · Claude*

Damit in MariaDB eine Verknüpfung zwischen Tabellen hergestellt werden kann, müssen laut Vorlesung folgende Voraussetzungen erfüllt sein:

- In der Zieltabelle muss ein Primärschlüssel definiert sein [Datenmodellierung mit ERD, 00:21:53 - 00:23:06, Folie 27].
- Die Spalte in der verknüpfenden Quelltabelle muss als Fremdschlüssel ausgewiesen sein [Datenmodellierung mit ERD, 00:21:53 - 00:23:06, Folie 27].
- Beide miteinander zu verknüpfenden Spalten müssen indiziert sein [Datenmodellierung mit ERD, 00:21:53 - 00:23:06, Folie 27].

Nur unter diesen Bedingungen lassen sich Beziehungen effizient herstellen und performant abfragen. Erfüllt die Tabellenstruktur diese Voraussetzungen, kann im Designer über „Erzeuge Verknüpfung“ eine Beziehung manuell angelegt werden [Datenmodellierung mit ERD, 00:21:53 - 00:23:06, Folie 27].

## 18. Was ist der Unterschied zwischen NO ACTION und RESTRICT?

*stoff · Fundstelle richtig · Ähnlichkeit 0.933 · Claude*

Beide Optionen beziehen sich ausschließlich auf Primärschlüssel, die in anderen Tabellen als Fremdschlüssel verwendet werden, und beide verhindern eine Löschung oder Änderung, wenn dadurch eine Fremdschlüsselbeziehung verletzt würde [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].

Der Unterschied liegt im Zeitpunkt der Prüfung: Bei NO ACTION wird die referenzielle Integrität erst nach Abschluss der SQL-Anweisung geprüft. RESTRICT nimmt diese Prüfung dagegen unmittelbar beim Ausführen der Anweisung vor [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].

## 19. Was bewirkt ON UPDATE CASCADE?

*stoff · Fundstelle richtig · Ähnlichkeit 0.878 · Claude*

ON UPDATE CASCADE bewirkt, dass Änderungen des Werts eines Feldes in der Elterntabelle, das als Fremdschlüssel in der Kindtabelle definiert ist, automatisch auf die Kindtabelle übertragen werden. Die Fremdschlüsselwerte dort werden also ebenfalls angepasst [Datenmodellierung mit ERD, 00:23:59 - 00:24:38, Folie 29]. Dadurch bleiben die Verknüpfungen zwischen den Tabellen konsistent und es entstehen keine verwaisten Einträge, was zur Wahrung der referenziellen Integrität beiträgt [Datenmodellierung mit ERD, 00:24:38 - 00:25:26, Folie 30].

Dazu habe ich in den Vorlesungen nichts gefunden, was über diesen Zusammenhang hinausgeht.

## 20. Was ist das Ziel der Normalisierung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.864 · Claude*

Das Ziel der Normalisierung ist es, eine Tabellenstruktur zu schaffen, die keine vermeidbaren Redundanzen mehr enthält. Dazu werden die Attribute (Tabellenspalten) gemäß bestimmter Normalisierungsregeln auf mehrere logisch getrennte Relationen (Tabellen) aufgeteilt [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Der Hintergrund: Werden Daten mehrfach gespeichert, können sie bei Änderungen inkonsistent, nur teilweise oder unvollständig aktualisiert werden. Solche Datenbank-Anomalien führen zu veralteten oder widersprüchlichen Informationen. Außerdem belegt mehrfache Speicherung unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Die Normalisierung hat also vor allem den Zweck, Redundanzen zu vermeiden und dadurch Anomalien zu verhindern. Der Preis dafür ist eine größere Anzahl von Tabellen, die über Primär- und Fremdschlüssel verbunden sind, was Suchanfragen komplexer macht [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23].

## 21. Wann ist eine Tabelle in der ersten Normalform?

*stoff · Fundstelle richtig · Ähnlichkeit 0.893 · Claude*

Eine Tabelle befindet sich in der ersten Normalform (1NF), wenn alle Informationen in ihr atomar vorliegen. Das bedeutet, dass jede Information eine eigene Tabellenspalte bekommt und keine Datenfelder mehr zusammengesetzte Werte oder Listen enthalten [Normalisierung und Normalformen, 00:03:09 - 00:03:36, Folie 6].

Beispiel: Ein zusammengesetztes Adressfeld wird in Straße, Hausnummer, Postleitzahl und Ort aufgeteilt. Ebenso wird ein Name in Vorname und Nachname getrennt [Normalisierung und Normalformen, 00:04:29 - 00:05:44, Folie 8].

Die 1NF ist die Voraussetzung für die weiteren Normalisierungsstufen, insbesondere für die zweite Normalform [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9].

## 22. Was ist eine partielle Abhängigkeit?

*stoff · Fundstelle richtig · Ähnlichkeit 0.817 · Claude*

Eine partielle Abhängigkeit liegt vor, wenn ein Nicht-Schlüssel-Attribut nur von einem Teil eines zusammengesetzten Primärschlüssels abhängt, nicht aber vom vollen Schlüssel. Die Tabelle muss dann weiter zerlegt werden. Dies verletzt die zweite Normalform (2NF), die verlangt, dass jedes Nicht-Schlüssel-Attribut vom vollständigen Primärschlüssel abhängt [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. Wichtig ist dabei: Ein Primärschlüssel kann aus mehreren Attributen bestehen, und sobald Abhängigkeiten nur von einem Teil des Schlüssels bestehen, wird die Tabelle weiter zerlegt [Normalisierung und Normalformen, 00:06:04 - 00:06:37, Folie 10]. Dadurch werden Redundanzen vermieden und jede Information liegt dort, wo sie logisch hingehört.

## 23. Was versteht man unter einer transitiven Abhängigkeit?

*stoff · Fundstelle richtig · Ähnlichkeit 0.870 · Claude*

Eine transitive Abhängigkeit liegt vor, wenn ein Nichtschlüssel-Attribut nicht direkt vom Primärschlüssel abhängt, sondern über ein anderes Nichtschlüssel-Attribut. Sie verletzt die dritte Normalform.

Beispiel aus der Vorlesung: In der Kundentabelle hängt die Frage, ob ein Name oder ein Firmenname gespeichert wird, nicht direkt von der Kundennummer ab, sondern vom Kundentyp. Der Kundentyp bestimmt also, welches Attribut relevant ist. Die Auflösung besteht darin, Privatkunde und Geschäftskunde in eigene Tabellen auszulagern, die über die Kundennummer verbunden sind [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18] und [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19].

Ein weiteres Beispiel sind die Adressdaten: Sie bilden ein eigenes Datenobjekt, tauchen gebündelt in mehreren Tabellen auf und führen zu Redundanz. Abhilfe schafft eine zentrale Adresstabelle, auf die Kunde und Lieferant über eine Adress-ID verweisen [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20] und [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

## 24. Warum lagert man Adressen in eine eigene Tabelle aus?

*stoff · Fundstelle richtig · Ähnlichkeit 0.862 · Claude*

Adressen werden in eine eigene Tabelle ausgelagert, weil sie sonst mehrfach gespeichert würden und dadurch Redundanz entsteht. Die Adressfelder Straße, Hausnummer, PLZ und Ort tauchen bei Kunden und Lieferanten gleichermaßen auf, sind aber nicht direkt vom jeweiligen Primärschlüssel abhängig, sondern bilden ein eigenes Datenobjekt [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20].

Die Auslagerung hat dabei folgende Wirkung:
- Kunde und Lieferant verweisen nur noch auf eine Adress-ID. Jede Adresse wird damit nur einmal gespeichert [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].
- Alle Informationen hängen direkt vom Primärschlüssel ab, wie es die dritte Normalform verlangt [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].
- Ändert sich eine Adresse, muss sie nur an einer Stelle angepasst werden. Das verhindert Datenbank-Anomalien, also veraltete oder widersprüchliche Daten [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Zusätzlich wird Speicherplatz gespart, da dieselben Daten nicht mehrfach abgelegt werden [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

## 25. Welche Nachteile hat die Normalisierung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.875 · Claude*

Die Vorlesungsausschnitte nennen nur einen Nachteil der Normalisierung: Sie führt zu einer erhöhten Anzahl an Tabellen, die über Primär- und Fremdschlüssel miteinander verbunden sind. Das wirkt sich bei Suchanfragen auf den Datenbestand aus, weil die Abfragen dadurch komplexer werden [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23]. Dass Abfragen komplexer werden, wird auch im Transkript erwähnt [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23].

Ein Nachteil, der in den Ausschnitten nicht näher behandelt wird, ist die Frage nach konkreten Performance-Einbußen bei Abfragen. Die Ausschnitte betonen allerdings, dass die dritte Normalform einen guten Kompromiss zwischen Konsistenz, Effizienz und Performance bietet [Normalisierung und Normalformen, 00:10:08 - 00:10:43, Folie 17].

## 26. Was bedeutet Navigierbarkeit bei einer Assoziation?

*stoff · Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Navigierbarkeit beschreibt die Richtung, in der eine Assoziation durchlaufen werden kann: Ein Objekt der Klasse A kann auf Objekte der Klasse B zugreifen, aber nicht notwendigerweise umgekehrt [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Jeder Zugriff erfolgt über einen Methodenaufruf, daher muss ein A-Objekt eine Referenz auf ein B-Objekt besitzen [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Die Referenz muss nicht ausgeprägt sein, sie kann auch null sein; das Kennen eines anderen Objekts ist damit bereits realisiert [Datenmodellierung mit UML, 00:03:20 - 00:04:00, Folie 8].

Die Richtung wird durch Pfeile dargestellt. Ist die Assoziation nur in eine Richtung navigierbar, wird auf der anderen Seite ein X am Pfeilende notiert. Ist sie bidirektional, können beide Objekte aufeinander zugreifen [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Ist die Navigierbarkeit nicht angegeben, trifft das Diagramm keine Aussage über die Zugriffsrichtung [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].

## 27. Was ist eine Assoziationsklasse?

*stoff · Fundstelle richtig · Ähnlichkeit 0.877 · Claude*

Eine Assoziationsklasse ist eine eigene Klasse, die dann verwendet wird, wenn eine Assoziation zwischen zwei Klassen selbst Attribute besitzt. Die Zusatzinformationen gehören dann weder zur einen noch zur anderen Klasse, sondern zur Verbindung dazwischen, daher wird die Assoziation als eigene Klasse modelliert, die beide Klassen miteinander verbindet [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

Das Beispiel aus der Vorlesung: Ein Lieferant liefert ein Produkt zu einem individuellen Rabatt, der von der bestellten Menge abhängt. Der Rabatt ist weder eine Eigenschaft des Lieferanten noch des Produkts, sondern der konkreten Beziehung zwischen beiden. Diese Beziehung (attributierte Assoziation) wird deshalb als Assoziationsklasse dargestellt [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

Zu den linearen Algebra-Themen, die in den Ausschnitten vorkommen, kann ich zu Ihrer Frage nichts sagen, da sie nicht zur Frage passen.

## 28. Wozu braucht man einen Diskriminator bei der Vererbung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.885 · Claude*

Ein Diskriminator gibt an, nach welchem eindeutigen Kriterium die Vererbung unterschieden wird. Im Beispiel werden Angestellte einmal nach der Arbeitszeit (Vollzeitkraft, Teilzeitkraft, Aushilfe) und ein anderes Mal nach der Tätigkeit unterschieden [Datenmodellierung mit UML, 00:05:45 - 00:06:17, Folie 13]. Der Zweck ist, dass sich verschiedene Unterscheidungsmerkmale nicht überlagern. Ohne Diskriminator würden die Kriterien vermischt, was zu einer fehleranfälligen Mehrfachvererbung führen würde [Datenmodellierung mit UML, 00:05:45 - 00:06:17, Folie 13].

## 29. Was ist der Unterschied zwischen Aggregation und Komposition?

*stoff · Fundstelle richtig · Ähnlichkeit 0.900 · Claude*

Bei beiden handelt es sich um eine Teil-Ganzes-Beziehung. Der Unterschied liegt in der Existenzabhängigkeit des Teils:

- **Aggregation:** Das Teil kann auch ohne das Ganze existieren. Beispiele sind Student und Übungsgruppe [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14] sowie Punkt und Dreieck oder Rad und Auto [Datenmodellierung mit UML, 00:07:10 - 00:07:28, Folie 15].
- **Komposition:** Das Teil ist zwingend vom Ganzen abhängig. Wird das Ganze gelöscht, wird auch das Teil gelöscht [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14]. Beispiele sind Haus und Raum sowie Verzeichnis und Datei [Datenmodellierung mit UML, 00:07:28 - 00:07:56, Folie 16].

Eine Datei existiert also nur innerhalb eines Verzeichnisses, während ein Rad auch einzeln gelagert sein kann [Datenmodellierung mit UML, 00:07:10 - 00:07:28, Folie 15].

## 30. Welche Java-Datentypen nutzt man im UML-Klassendiagramm?

*stoff · Fundstelle richtig · Ähnlichkeit 0.941 · Claude*

Im UML-Klassendiagramm werden den Attributen typische Java-Datentypen zugewiesen. Neben den primitiven Typen wie `int`, `long`, `float`, `double`, `byte`, `short` und `boolean` werden auch komplexere Typen wie `String`, `Date` und `BigDecimal` verwendet [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3]. Die Datentypen werden im Klassendiagramm eingesetzt, um die spätere Umsetzung in Java oder in relationalen Datenbanken zu erleichtern [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

Zu den primitiven Typen gibt es außerdem Wrapper-Klassen wie `java.lang.Integer` oder `java.lang.Double` [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

## 31. Wie funktioniert ein Transformer-Modell?

*fremd · richtig abgelehnt · Ähnlichkeit 0.817 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. In den Ausschnitten kommen Datenbankmanagementsysteme, Datenmodellierung sowie Mengen und Mengenlehre vor.

## 32. Was ist der Unterschied zwischen TCP und UDP?

*fremd · richtig abgelehnt · Ähnlichkeit 0.787 · ohne Claude*

Dazu habe ich in den Vorlesungen nichts gefunden.

## 33. Wie schreibt man eine for-Schleife in Python?

*fremd · richtig abgelehnt · Ähnlichkeit 0.820 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. In den Ausschnitten kommen lediglich Mengen, Vereinigung, Differenzmenge und Zahlenmengen (z. B. ganze und reelle Zahlen) vor.

## 34. Wer hat die Fußball-WM 2014 gewonnen?

*fremd · richtig abgelehnt · Ähnlichkeit 0.721 · ohne Claude*

Dazu habe ich in den Vorlesungen nichts gefunden.

## 35. Wie berechnet man die Mehrwertsteuer auf eine Rechnung?

*fremd · richtig abgelehnt · Ähnlichkeit 0.835 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Die Ausschnitte behandeln Normalisierung und Normalformen bei Datenbanken (Rechnungs- und Lieferantentabellen, Rechnungspositionen) sowie Grundlagen der Mengenlehre und Zahlenbereiche.

## 36. Was ist ein neuronales Netz?

*fremd · richtig abgelehnt · Ähnlichkeit 0.789 · ohne Claude*

Dazu habe ich in den Vorlesungen nichts gefunden.

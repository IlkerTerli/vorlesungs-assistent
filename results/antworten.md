# Antworten auf die Testfragen (testfragen.csv)

## 1. Aus welchen zwei Teilen besteht ein Datenbanksystem?

*stoff · Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Ein Datenbanksystem besteht aus zwei Teilen:

1. **Dem Datenbankmanagementsystem (DBMS):** Die Verwaltungssoftware, die als Vermittler zwischen der Datenbasis und den Programmen bzw. Benutzenden dient und dafür sorgt, dass Daten korrekt gespeichert, gelesen, verändert oder gelöscht werden [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2]; [Grundlegende Definitionen, 00:01:15 - 00:01:39, Folie 3].

2. **Der Datenbank (DB) im engeren Sinn:** Die Menge der zu verwaltenden Daten, zum Teil auch „Datenbasis“ genannt [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].

## 2. Welche Aufgaben übernimmt ein Datenbankmanagementsystem?

*stoff · Fundstelle richtig · Ähnlichkeit 0.915 · Claude*

Ein Datenbankmanagementsystem (DBMS) ist die Verwaltungssoftware eines Datenbanksystems. Seine wesentlichen Aufgaben sind:

- **Strukturierte Speicherung:** Es organisiert intern die Speicherung der Daten [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Zugriffskontrolle:** Es kontrolliert alle lesenden und schreibenden Zugriffe auf die Datenbank und sorgt dafür, dass nur zulässige Operationen ausgeführt werden [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Festlegung des Datenmodells:** Es legt das zugrunde liegende Datenbankmodell fest, etwa das relationale Modell [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Sicherung der Anforderungen:** Es hat einen Großteil der Anforderungen an eine Datenbank zu sichern [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5].
- **Transaktions- und Wiederherstellung:** Der Recovery-Manager protokolliert alle Änderungen und sorgt dafür, dass entweder alles gespeichert oder bei Fehlern alles zurückgesetzt wird [Grundlegende Definitionen, 00:06:31 - 00:06:41, Folie 6].

Außerdem bestimmt das DBMS maßgeblich Funktionalität und Geschwindigkeit des Systems [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5]. Intern ist es in Schichten gegliedert, die von der SQL-Anfrage über Compiler/Optimizer und Executor bis zum Disk-Manager reichen [Grundlegende Definitionen, 00:02:58 - 00:04:11, Folie 6].

Zu den Aufgaben des Transaktions-Managers und des Lock-Managers liegen in den Ausschnitten nur Stichworte vor; die genaue Funktionsweise dieser Komponenten wird darin nicht behandelt.

## 3. Wofür ist der Recovery-Manager zuständig?

*stoff · Fundstelle richtig · Ähnlichkeit 0.848 · Claude*

Der Recovery-Manager ist dafür zuständig, dass das System nach einem Fehler, zum Beispiel einem Stromausfall, wieder in einen korrekten Zustand zurückkehren kann. Er protokolliert alle Änderungen und sorgt dafür, dass entweder alles gespeichert oder alles zurückgesetzt wird, falls etwas schiefläuft [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6]. Dabei arbeitet er mit dem Transaktionsmanager zusammen, der sicherstellt, dass zusammenhängende Befehle vollständig oder gar nicht ausgeführt werden [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

## 4. Was macht der Lock-Manager in einem DBMS?

*stoff · Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Der Lock-Manager sorgt dafür, dass mehrere Nutzer oder Programme nicht gleichzeitig dieselben Daten ändern. Dazu vergibt er Sperren (Locks), um Kollisionen zu vermeiden [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

Er ist eine Komponente, die neben dem Transaktionsmanager auf der Seite der Mengenzugriffe liegt und damit den parallelen Zugriff auf die Datenbank koordiniert [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

## 5. Was ist ein Skalarwert?

*stoff · Fundstelle richtig · Ähnlichkeit 0.842 · Claude*

Ein Skalarwert ist ein konkreter, einzelner Wert in einem bestimmten Feld bzw. der Wert eines Attributs in einem Tupel, z. B. der Vorname „Anna“ [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7]. Ein Tupel ist dabei eine Zeile einer Tabelle, also ein Datensatz, und ein Attribut die zugehörige Spalte [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7].

Die Vorlesungsausschnitte zu Mengen, Zahlen und algebraischen Strukturen [LinADI 1a, 00:01:54 - 00:02:55] enthalten dagegen keine Erklärung des Begriffs „Skalarwert“ im Sinne von Datenbanken.

## 6. Welche Grundoperationen gibt es in der Relationenalgebra?

*stoff · Fundstelle richtig · Ähnlichkeit 0.876 · Claude*

Laut den Vorlesungsausschnitten besteht ein übliches minimales System der Relationenalgebra aus sechs Grundoperationen: Projektion, Selektion, Kreuzprodukt, Vereinigung, Differenz und Umbenennung [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

Kurz erklärt:
- **Projektion**: Auswahl bestimmter Spalten [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].
- **Selektion**: Auswahl bestimmter Zeilen, die einem Kriterium entsprechen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].
- **Kreuzprodukt**: Kombination aller möglichen Zeilenpaare aus zwei Tabellen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].
- **Vereinigung** und **Differenz**: Vergleich von Tabellen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].
- **Umbenennung**: Änderung von Tabellen- oder Attributnamen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

Die Ausschnitte erläutern die Operationen nur kurz und gehen nicht auf ihre formalen Definitionen oder Schreibweisen ein; dazu finden sich in den bereitgestellten Ausschnitten keine Angaben.

## 7. Warum leben Datenmodelle länger als Programme?

*stoff · Fundstelle richtig · Ähnlichkeit 0.913 · Claude*

Datenmodelle leben länger als Programme, weil Daten auch dann weiter genutzt werden, wenn die Software, die sie einst verarbeitet hat, ersetzt wird. Daher sollten Daten grundsätzlich allen Anwendungen zur Verfügung stehen, die sie benötigen, und nicht nur einer bestimmten IT-Anwendung gehören. Die Kernaussage lautet: „Daten sind stabil, Funktionen sind es nicht.“ [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10]

Die Vorlesungsausschnitte gehen auf die Gründe für die längere Lebensdauer nicht weiter ein, sodass nicht erläutert wird, warum genau Funktionen und Prozesse schneller veralten als Daten.

## 8. Was passiert in der Designphase mit dem logischen Modell?

*stoff · Fundstelle richtig · Ähnlichkeit 0.872 · Claude*

In der Designphase wird das konzeptuelle Modell in ein logisches Datenbankmodell überführt. Dabei werden technische Details ergänzt, etwa wie die Daten gespeichert werden, welche Feldlängen erlaubt sind und welche Datentypen verwendet werden [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12]. Das logische Modell muss dabei den Regeln des gewählten Datenbankmodells entsprechen, in der Regel dem relationalen Modell mit Tabellen, Spalten und Schlüsseln [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12]. Diese Phase wird auch als Designphase bezeichnet und entspricht dem technischen Modell in der UML [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12].

## 9. Wer standardisiert SQL?

*stoff · Fundstelle richtig · Ähnlichkeit 0.888 · Claude*

Die Sprache SQL wird von einem gemeinsamen Gremium von ISO und IEC standardisiert, unter Mitwirkung nationaler Normungsgremien wie ANSI oder DIN [Grundlegende Definitionen, 00:13:44 - 00:14:19, Folie 16]. Im Transkript wird dieses Gremium etwas vereinfacht als „internationales Gremium, darunter die ISO und die DIN“ beschrieben [Grundlegende Definitionen, 00:13:17 - 00:13:44, Folie 15]. Die Folie ist hier genauer, weshalb sie maßgeblich ist.

Ziel der Standardisierung ist, die Anwendungen unabhängig vom eingesetzten DBMS zu machen. Fast alle gängigen Datenbanksysteme unterstützen SQL, allerdings in unterschiedlichem Umfang und mit leicht abweichenden Dialekten [Grundlegende Definitionen, 00:13:44 - 00:14:19, Folie 16].

## 10. Wofür steht die Abkürzung CRUD?

*stoff · Fundstelle richtig · Ähnlichkeit 0.879 · Claude*

CRUD steht für die vier grundlegenden Operationen persistenter Speicher: **C**reate (Datensatz anlegen), **R**ead (Datensatz auslesen), **U**pdate (Datensatz aktualisieren) und **D**elete (Datensatz löschen) [Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17].

Vielfach werden diese Operationen über eine Persistenz-Schicht umgesetzt, die die relationale Repräsentation der Informationen auf eine objektorientierte Ebene hebt [Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17].

Alle CRUD-Aktionen starten in der Benutzungsoberfläche, durchlaufen die logischen Ebenen der Anwendung und werden schließlich in der untersten Schicht, der Persistenz-Schicht, tatsächlich ausgeführt, da nur dort der direkte Zugriff auf die Datenbank erfolgt [Grundlegende Definitionen, 00:14:55 - 00:15:36, Folie 18].

## 11. Wer hat das ER-Modell erfunden und wann?

*stoff · Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Das ER-Modell wurde 1976 von Peter Chen vorgestellt; die Chen-Notation ist die klassische Form davon [Datenmodellierung mit ERD, 00:00:57 - 00:01:46, Folie 3]. Die Beschreibungsmittel für Generalisierung und Aggregation führte Smith 1977 ein, und Ende der 1980er Jahre folgten Weiterentwicklungen durch Wong und Katz [Datenmodellierung mit ERD, 00:00:57 - 00:01:46, Folie 3].

## 12. Was ist ein Schlüsselkandidat?

*stoff · Fundstelle richtig · Ähnlichkeit 0.877 · Claude*

Ein Schlüsselkandidat ist ein Attribut oder eine Attributkombination, die einen Datensatz eindeutig identifiziert. Er wäre prinzipiell in der Lage, einen Primärschlüssel zu bilden. In einer Tabelle gibt es oft mehrere gültige Schlüsselkandidaten, von denen man dann genau einen als Primärschlüssel auswählt [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10].

Ein Beispiel: In einer Tabelle Mitarbeiter wären sowohl die Mitarbeiternummer als auch der Name prinzipiell Schlüsselkandidaten. In der Praxis wählt man jedoch die Mitarbeiternummer als Primärschlüssel, da zwei Mitarbeiter denselben Namen haben könnten [Datenmodellierung mit ERD, 00:06:34 - 00:07:18, Folie 10].

## 13. Wie bildet man eine N:M-Beziehung in Tabellen ab?

*stoff · Fundstelle richtig · Ähnlichkeit 0.873 · Claude*

Eine N:M-Beziehung lässt sich in relationalen Datenbanken nicht direkt abbilden. Stattdessen wird eine separate Verknüpfungstabelle (Verbindungstabelle) angelegt [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].

Dabei gilt Folgendes:

- Die Verknüpfungstabelle enthält als Fremdschlüssel die Primärschlüssel beider beteiligten Tabellen R und S [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].
- Diese beiden Fremdschlüssel bilden zusammen den zusammengesetzten Primärschlüssel der Verknüpfungstabelle [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].
- Die Verknüpfungstabelle kann zusätzlich beziehungsspezifische Attribute enthalten, etwa ein Anmelde datum oder eine Rollenbezeichnung [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17].

Daraus ergibt sich, dass eine N:M-Beziehung technisch aus zwei 1:N-Beziehungen besteht, nämlich jeweils von R bzw. S zur Verknüpfungstabelle [Datenmodellierung mit ERD, 00:09:16 - 00:09:58, Folie 14].

Bei einer reflexiven N:M-Beziehung, bei der eine Tabelle mit sich selbst verknüpft ist (z. B. „ist Vorgesetzter von“ in einer Personaltabelle), verweisen beide Fremdschlüssel der Verknüpfungstabelle auf dieselbe Tabelle [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

## 14. Was ist eine reflexive Beziehung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.863 · Claude*

Eine reflexive Beziehung liegt vor, wenn eine N:M-Beziehung innerhalb derselben Tabelle besteht [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18]. Da sich die Datensätze einer Tabelle dann selbst zuordnen, benötigt man in relationalen Datenbanken eine eigene Verknüpfungstabelle. Diese enthält zwei Fremdschlüssel, die beide auf dieselbe Tabelle verweisen [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

Beispiel aus der Vorlesung: Um die Beziehung „IstVorgesetzterVon“ in der Personaltabelle abzubilden, wird eine Tabelle „IstChefVon“ mit den Spalten Vorgesetzter und Untergebener eingeführt. Beide verweisen auf die Personalnummer. Der zusammengesetzte Primärschlüssel besteht aus der Kombination dieser beiden Spalten [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

## 15. Woran erkennt man eine schwache Entität?

*stoff · Fundstelle richtig · Ähnlichkeit 0.901 · Claude*

Eine schwache Entität erkennt man daran, dass sie nicht allein durch ihre eigenen Attribute identifiziert werden kann. Sie benötigt einen Fremdschlüssel, der auf den Primärschlüssel der übergeordneten starken Entität verweist. Zusammen mit ihren eigenen Attributen bildet dieser Fremdschlüssel den Primärschlüssel der schwachen Entität [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

Im Diagramm wird die schwache Entität durch eine doppelte Umrahmung dargestellt [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20].

Außerdem kann eine schwache Entität nicht ohne die zugehörige starke Entität existieren. Die Beziehung ist daher existenziell notwendig. Dieser Zusammenhang ähnelt der Komposition oder einer Vererbungshierarchie in der Objektorientierung [Datenmodellierung mit ERD, 00:17:35 - 00:17:55, Folie 20].

## 16. Was ist die Krähenfuß-Notation?

*stoff · Fundstelle richtig · Ähnlichkeit 0.871 · Claude*

Die Krähenfuß-Notation ist die Martin-Notation zur Darstellung von ER-Diagrammen. Sie wird als weit verbreitete Werkzeug-Diagramm-Sprache im Information Engineering eingesetzt und verwendet spezielle grafische Elemente für Beziehungstypen und Kardinalitäten. Ein Krähenfuß steht für „viele“, ein senkrechter Strich für „genau 1“ und ein kleiner Kreis für „optional“ [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22]; [Datenmodellierung mit ERD, 00:20:34 - 00:21:27, Folie 24]. Ein Beispiel ist die Beziehung „Person geboren in Ort“, bei der die Kardinalitäten an den Linien abzulesen sind [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23].

## 17. Was muss in MariaDB erfüllt sein, damit man Tabellen verknüpfen kann?

*stoff · Fundstelle richtig · Ähnlichkeit 0.924 · Claude*

Damit in MariaDB eine Verknüpfung zwischen Tabellen hergestellt werden kann, müssen laut Vorlesung folgende Voraussetzungen erfüllt sein:

- **Primärschlüssel in der Zieltabelle:** Die Zieltabelle muss einen Primärschlüssel besitzen [Datenmodellierung mit ERD, 00:21:53 - 00:23:06, Folie 27].
- **Fremdschlüssel in der Quelltabelle:** Die Spalte in der verknüpfenden Tabelle (Quelltabelle) muss als Fremdschlüssel ausgewiesen sein [Datenmodellierung mit ERD, 00:21:53 - 00:23:06, Folie 27].
- **Indizierte Spalten:** Beide miteinander zu verknüpfenden Spalten müssen indiziert sein. Nur dann lassen sich Beziehungen effizient herstellen und performant abfragen [Datenmodellierung mit ERD, 00:21:53 - 00:23:06, Folie 27].

Erst wenn diese Bedingungen erfüllt sind, lässt sich im Designer von phpMyAdmin über „Erzeuge Verknüpfung" eine Beziehung manuell einrichten [Datenmodellierung mit ERD, 00:21:53 - 00:23:06, Folie 27].

## 18. Was ist der Unterschied zwischen NO ACTION und RESTRICT?

*stoff · Fundstelle richtig · Ähnlichkeit 0.930 · Claude*

Laut den Vorlesungsausschnitten beziehen sich beide Optionen ausschließlich auf Primärschlüssel, die in anderen Tabellen als Fremdschlüssel verwendet werden, und beide verhindern im Ergebnis eine Löschung oder Änderung, wenn dadurch eine Fremdschlüsselbeziehung verletzt würde [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].

Der Unterschied liegt im Zeitpunkt der Prüfung:
- **NO ACTION** prüft die referenzielle Integrität erst nach Abschluss der SQL-Anweisung [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].
- **RESTRICT** nimmt diese Prüfung dagegen unmittelbar beim Ausführen der Anweisung vor [Datenmodellierung mit ERD, 00:25:26 - 00:26:22, Folie 31].

Die beiden Aktionen gehören zu den Einstellungen für ON DELETE und ON UPDATE bei Fremdschlüsseln [Datenmodellierung mit ERD, 00:23:06 - 00:23:58, Folie 28].

## 19. Was bewirkt ON UPDATE CASCADE?

*stoff · Fundstelle richtig · Ähnlichkeit 0.878 · Claude*

ON UPDATE CASCADE bewirkt: Wird in der Elterntabelle der Inhalt eines Feldes geändert, das in der Kindtabelle als Fremdschlüssel definiert ist, werden die Fremdschlüsselwerte in der Kindtabelle automatisch angepasst. So bleibt die Verknüpfung erhalten und es entstehen keine verwaisten Einträge [Datenmodellierung mit ERD, 00:23:59 - 00:24:38, Folie 29]. Die Option wird beim Anlegen des Fremdschlüssels festgelegt, und ON UPDATE legt fest, was bei einer Änderung eines Primärschlüssels in der Elterntabelle passieren soll [Datenmodellierung mit ERD, 00:23:06 - 00:23:58, Folie 28].

## 20. Was ist das Ziel der Normalisierung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.864 · Claude*

Das Ziel der Normalisierung ist es, eine Tabellenstruktur zu schaffen, die keine vermeidbaren Redundanzen mehr enthält.

Dazu werden die Attribute (Tabellenspalten) gemäß bestimmter Normalisierungsregeln auf mehrere logisch getrennte Relationen (Tabellen) aufgeteilt [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Der Hintergrund: Bei redundanten Daten können Änderungen dazu führen, dass die mehrfach gespeicherten Informationen inkonsistent, unvollständig oder veraltet sind. Man spricht dann von Datenbank-Anomalien. Außerdem belegt die mehrfache Speicherung derselben Daten unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Als Nebeneffekt entsteht eine größere Anzahl an Tabellen, die über Primär- und Fremdschlüssel verbunden sind. Das macht Suchanfragen komplexer, wird aber in Kauf genommen, weil die Struktur konsistenter und wartbarer ist [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23].

## 21. Wann ist eine Tabelle in der ersten Normalform?

*stoff · Fundstelle richtig · Ähnlichkeit 0.893 · Claude*

Eine Tabelle ist in der ersten Normalform (1NF), wenn alle Informationen atomar vorliegen, d. h. jede Information eine eigene Spalte bekommt und jedes Datenfeld nur einen einzelnen, unteilbaren Wert enthält [Normalisierung und Normalformen, 00:03:09 - 00:03:36, Folie 6]. Keine Listen in einer Zelle und keine zusammengesetzten Felder sind erlaubt.

Ein Beispiel: Eine Kundenanschrift wie „Gartenweg 3, 50667 Köln“ wird in getrennte Spalten für Straße, Hausnummer, Postleitzahl und Ort aufgeteilt. Ebenso wird der Name in Vorname und Nachname getrennt [Normalisierung und Normalformen, 00:04:29 - 00:05:44, Folie 8].

## 22. Was ist eine partielle Abhängigkeit?

*stoff · Fundstelle richtig · Ähnlichkeit 0.817 · Claude*

Eine partielle Abhängigkeit liegt vor, wenn ein Nicht-Schlüssel-Attribut nur von einem Teil eines zusammengesetzten Primärschlüssels abhängt, nicht vom gesamten Schlüssel. Sie verletzt die zweite Normalform. Ist sie vorhanden, muss die Tabelle weiter zerlegt werden, damit jede Information dort liegt, wo sie logisch hingehört, und Redundanzen vermieden werden [Normalisierung und Normalformen, 00:06:04 - 00:06:37, Folie 10]. Dabei wird auch erklärt, dass die zweite Normalform verlangt, dass jedes Nicht-Schlüssel-Attribut vollständig vom gesamten Primärschlüssel abhängt; besteht der Schlüssel etwa aus zwei Spalten, dürfen die übrigen Spalten nicht nur von einer davon abhängen [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9].

## 23. Was versteht man unter einer transitiven Abhängigkeit?

*stoff · Fundstelle richtig · Ähnlichkeit 0.870 · Claude*

Eine transitive Abhängigkeit liegt vor, wenn ein Nicht-Schlüsselattribut nicht direkt vom Primärschlüssel abhängt, sondern über ein anderes Nicht-Schlüsselattribut. Sie verletzt die dritte Normalform (3NF).

Ein Beispiel aus den Vorlesungen: In der Tabelle Kunde hängt die Frage, ob ein Name oder ein Firmenname eingetragen ist, nicht von der Kundennummer ab, sondern vom Kundentyp. Der Kundentyp bestimmt also, welches Attribut relevant ist [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18]. Die Lösung besteht darin, die Abhängigkeit aufzulösen, indem man spezialisierte Tabellen wie Privatkunde und Geschäftskunde einführt, die über die Kundennummer verbunden sind [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19].

Eine ähnliche Situation zeigt sich bei den Adressdaten: Straße, Hausnummer, PLZ und Ort hängen nicht vom Primärschlüssel ab, sondern bilden ein eigenes Datenobjekt. Deshalb wird eine zentrale Adress-Tabelle eingeführt, auf die Kunde und Lieferant über eine Adress-ID verweisen [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20] [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

Zwischen PLZ und Ort besteht zudem eine weitere Abhängigkeit, die sich durch eine separate PLZ-Ort-Tabelle auflösen lässt. Diese Feinoptimierung geht über die klassische 3NF hinaus [Normalisierung und Normalformen, 00:12:37 - 00:13:07, Folie 22].

## 24. Warum lagert man Adressen in eine eigene Tabelle aus?

*stoff · Fundstelle richtig · Ähnlichkeit 0.862 · Claude*

Man lagert Adressen in eine eigene Tabelle aus, um Redundanzen zu vermeiden und die dritte Normalform (3NF) zu erfüllen.

Die Adressdaten (Straße, Hausnummer, PLZ, Ort) tauchen bei Kunden und Lieferanten gleichermaßen auf. Sie hängen nicht direkt vom Primärschlüssel der jeweiligen Tabelle ab, sondern bilden ein eigenes Datenobjekt. Dadurch treten dieselben Daten mehrfach auf, was zu Redundanz und damit zu einer Verletzung der 3NF führt [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20].

Die Lösung ist eine zentrale Adress-Tabelle: Kunde und Lieferant verweisen nur noch über eine Adress-ID auf ihre Adresse. So wird jede Adresse nur einmal gespeichert, doppelte Daten werden vermieden und alle Informationen hängen direkt vom Primärschlüssel ab [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

Dies verhindert außerdem Datenbank-Anomalien: Ändert sich eine Adresse, muss sie nur an einer Stelle angepasst werden, sodass keine widersprüchlichen Daten entstehen und Speicherplatz gespart wird [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

Eine weitere Optimierung ist möglich: Da PLZ und Ort in fester Beziehung stehen, könnte man in der Adresstabelle nur die PLZ speichern und den Ort über eine separate PLZ-Ort-Tabelle verwalten. Das geht über die klassische 3NF hinaus, kann aber bei sehr großen Datenmengen sinnvoll sein [Normalisierung und Normalformen, 00:12:37 - 00:13:07, Folie 22].

## 25. Welche Nachteile hat die Normalisierung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.875 · Claude*

Die Vorlesungsausschnitte nennen zwar Auswirkungen der Normalisierung, aber keine ausdrücklichen „Nachteile“. Die Normalisierung führt laut [Normalisierung und Normalformen, 00:13:07 - 00:13:35, Folie 23] zu einer erhöhten Anzahl an Tabellen, die über Primär-/Fremdschlüssel miteinander verbunden sind. Die Folie stellt dabei die Frage, welche Auswirkung dies auf Suchanfragen hat. Das Transkript dieser Stelle beantwortet sie: Die Abfragen werden komplexer, weil mehr Tabellen über Schlüssel verknüpft werden müssen.

Als Ausgleich nennt die Vorlesung die dritte Normalform: Sie bietet nach [Normalisierung und Normalformen, 00:10:08 - 00:10:43, Folie 17] einen guten Kompromiss, da sie Anomalien und Redundanzen verhindert und dennoch genügend Performance für SQL-Abfragen bietet.

Welche Nachteile genau gemeint sind oder wie stark sie ins Gewicht fallen, wird in den bereitgestellten Ausschnitten nicht weiter behandelt. Insbesondere fehlen Aussagen zu Performance-Einbußen im Detail oder zu Strategien, um diese zu vermeiden.

## 26. Was bedeutet Navigierbarkeit bei einer Assoziation?

*stoff · Fundstelle richtig · Ähnlichkeit 0.905 · Claude*

Navigierbarkeit beschreibt die Richtung, in der eine Assoziation durchlaufen werden kann. Ist eine Assoziation von A nach B navigierbar, können Objekte von A auf Objekte von B zugreifen, aber nicht notwendigerweise umgekehrt [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Jeder solche Zugriff erfolgt über einen Methodenaufruf, daher muss ein A-Objekt eine Referenz auf ein B-Objekt besitzen [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7].

Die Referenz muss nicht immer belegt sein, sie kann auch null sein. Die Kenntnis eines anderen Objekts ist damit bereits realisiert, etwa bei „Jedes Tier hat einen Namen“: Jedes Tier-Objekt besitzt bei seiner Erstellung eine Referenz „name“ auf ein String-Objekt [Datenmodellierung mit UML, 00:03:20 - 00:04:00, Folie 8].

In der UML wird die Richtung durch Pfeile dargestellt. Ist eine Assoziation nur einseitig navigierbar, trägt die Gegenseite ein X; bei einer bidirektionalen Assoziation sind beide Richtungen navigierbar [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7; Transkript 00:02:26 - 00:03:20].

Zur Frage, wie die Navigierbarkeit bei Assoziationsklassen oder mehrgliedrigen Assoziationen genau behandelt wird, finde ich in den bereitgestellten Ausschnitten keine Angaben.

## 27. Was ist eine Assoziationsklasse?

*stoff · Fundstelle richtig · Ähnlichkeit 0.877 · Claude*

Eine Assoziationsklasse wird verwendet, wenn eine Assoziation zwischen zwei Klassen eigene Attribute besitzt. Diese Zusatzinformationen gehören weder zur einen noch zur anderen Klasse, sondern zur Verbindung selbst, und werden deshalb in einer eigenen Klasse hinterlegt, die die beiden Objekte miteinander verbindet [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

Beispiel: Ein Lieferant liefert ein Produkt zu einem individuellen Rabatt, der von der bestellten Menge abhängt. Dieser Rabatt gehört weder zum Lieferanten noch zum Produkt, sondern zur Beziehung zwischen beiden. Man modelliert ihn daher als Assoziationsklasse [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

In der UML wird eine solche Klasse über eine gestrichelte Linie mit der Assoziation verbunden; man spricht dann von einer attributierten Assoziation [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

## 28. Wozu braucht man einen Diskriminator bei der Vererbung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.891 · Claude*

Ein Diskriminator gibt bei der Vererbung das eindeutige Kriterium an, nach dem die Unterklassen unterschieden werden. Im Beispiel der Angestellten werden die Unterklassen einmal nach der Arbeitszeit (Vollzeit-/Teilzeitkraft) und einmal nach der Tätigkeit (z. B. Aushilfe) gebildet [Datenmodellierung mit UML, 00:05:45 - 00:06:17, Folie 13]. Dadurch vermeidet man, dass sich verschiedene Unterscheidungsmerkmale vermischen. Würden mehrere Kriterien ungeordnet kombiniert, entstünde eine fehleranfällige Mehrfachvererbung [Datenmodellierung mit UML, 00:05:45 - 00:06:17, Folie 13].

## 29. Was ist der Unterschied zwischen Aggregation und Komposition?

*stoff · Fundstelle richtig · Ähnlichkeit 0.900 · Claude*

Bei beiden handelt es sich um eine Teil-Ganzes-Beziehung. Der Unterschied liegt in der Existenzabhängigkeit des Teils:

- **Aggregation:** Das Teil kann auch ohne das Ganze existieren. Beispiele: Ein Punkt gehört zu beliebig vielen Dreiecken, kann aber auch allein existieren, und ein Rad kann einzeln gelagert sein, ohne an einem Auto montiert zu sein [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14; 00:07:10 - 00:07:28, Folie 15].
- **Komposition:** Das Teil ist zwingend vom Ganzen abhängig. Wird das Ganze gelöscht, wird auch das Teil gelöscht. Beispiele: Eine Rechnung und ihre Rechnungspositionen, ein Haus und seine Räume [Datenmodellierung mit UML, 00:06:17 - 00:07:10, Folie 14]. Ein Verzeichnis und seine Dateien sind ein weiteres Beispiel; wird das Verzeichnis gelöscht, verschwinden auch alle darin enthaltenen Dateien [Datenmodellierung mit UML, 00:07:32 - 00:07:56, Folie 16].

Die Komposition wird in UML mit einer ausgefüllten Raute dargestellt, die Aggregation mit einer leeren Raute.

Im Zusammenhang mit dem ERD gilt Ähnliches für schwache Entitätstypen: Sie können nicht ohne den zugehörigen starken Entitätstyp existieren, was an die Komposition erinnert [Datenmodellierung mit ERD, 00:17:35 - 00:17:55, Folie 20].

## 30. Welche Java-Datentypen nutzt man im UML-Klassendiagramm?

*stoff · Fundstelle richtig · Ähnlichkeit 0.941 · Claude*

Im UML-Klassendiagramm werden den Attributen typische Java-Datentypen zugewiesen. Neben den primitiven Typen wie `int`, `long`, `float`, `double`, `byte` und `short` werden auch komplexere Typen wie `String`, `Date` und `BigDecimal` verwendet [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3]. Die Typen sind so gewählt, dass sich die spätere Umsetzung in Java oder relationalen Datenbanken erleichtert [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

Die Attribute stehen im unteren Teil des Klassenrechtecks, jeweils in der Form `attribut: Datentyp` [Datenmodellierung mit UML, 00:00:00 - 00:00:53, Folie 2].

## 31. Wie funktioniert ein Transformer-Modell?

*fremd · richtig abgelehnt · Ähnlichkeit 0.817 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. In den Ausschnitten kommen nur Datenbankmodellierung, DBMS-Architektur sowie Mengenlehre vor.

## 32. Was ist der Unterschied zwischen TCP und UDP?

*fremd · richtig abgelehnt · Ähnlichkeit 0.787 · ohne Claude*

Dazu habe ich in den Vorlesungen nichts gefunden.

## 33. Wie schreibt man eine for-Schleife in Python?

*fremd · richtig abgelehnt · Ähnlichkeit 0.820 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Die Ausschnitte behandeln Mengenlehre (Mengenschreibweise, Vereinigung, Schnitt, Differenzmenge) und Zahlenmengen wie die reellen Zahlen; das Thema Programmierung mit Python kommt darin nicht vor.

## 34. Wer hat die Fußball-WM 2014 gewonnen?

*fremd · richtig abgelehnt · Ähnlichkeit 0.721 · ohne Claude*

Dazu habe ich in den Vorlesungen nichts gefunden.

## 35. Wie berechnet man die Mehrwertsteuer auf eine Rechnung?

*fremd · richtig abgelehnt · Ähnlichkeit 0.835 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. In den Ausschnitten kommen Rechnungen, Rechnungspositionen, Rabatte, Mengen und Mengenlehre vor, aber nicht die Mehrwertsteuer.

## 36. Was ist ein neuronales Netz?

*fremd · richtig abgelehnt · Ähnlichkeit 0.789 · ohne Claude*

Dazu habe ich in den Vorlesungen nichts gefunden.

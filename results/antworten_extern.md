# Antworten auf die Testfragen (testfragen_extern.csv)

## 1. Was ist eigentlich der Unterschied zwischen einer Datenbank, einem Datenbankmanagementsystem und einem Datenbanksystem?

*stoff · Fundstelle richtig · Ähnlichkeit 0.919 · Claude*

Die drei Begriffe hängen so zusammen: Das **Datenbanksystem (DBS)** ist das Gesamtsystem, das aus zwei Teilen besteht: dem DBMS und der Datenbank.

- **Datenbank (DB)**: Die Menge der zu verwaltenden Daten selbst, im engeren Sinn auch „Datenbasis“ genannt [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].
- **Datenbankmanagementsystem (DBMS)**: Die Verwaltungssoftware. Sie organisiert die strukturierte Speicherung, kontrolliert alle lesenden und schreibenden Zugriffe und legt das Datenbankmodell fest. Außerdem entscheidet sie maßgeblich über Funktionalität und Geschwindigkeit des Systems [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5]. Das DBMS steht als Vermittler zwischen der Datenbasis und den Programmen oder Benutzenden [Grundlegende Definitionen, 00:01:15 - 00:01:39, Folie 3].
- **Datenbanksystem (DBS)**: Das Gesamtsystem zur elektronischen Datenverwaltung, also DBMS plus DB. Seine Aufgabe ist es, große Datenmengen effizient, konsistent und dauerhaft zu speichern und benötigte Teilmengen bedarfsgerecht bereitzustellen [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2].

Kurz gesagt: Die **Datenbank** sind die Daten, das **DBMS** ist die Software, die sie verwaltet, und das **Datenbanksystem** ist beides zusammen.

## 2. Warum sollte ich eine relationale Datenbank verwenden, wenn ich meine Daten auch einfach in einer Excel-Tabelle speichern kann?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.881 · Claude*

Die Ausschnitte vergleichen relationale Datenbanken nicht direkt mit Excel, nennen aber mehrere Gründe für ein Datenbanksystem:

- **Kontrollierte Zugriffe:** Das Datenbankmanagementsystem (DBMS) organisiert die strukturierte Speicherung und kontrolliert alle lesenden und schreibenden Zugriffe. Es sorgt dafür, dass nur zulässige Operationen ausgeführt werden [Grundlegende Definitionen, 00:02:15, Folie 5].
- **Vermeidung von Redundanzen:** Wenn dieselben Daten mehrfach gespeichert sind, etwa eine Kundenadresse in mehreren Datensätzen, müssen Änderungen überall nachgezogen werden. Geschieht das nicht vollständig, entstehen Datenbank-Anomalien mit veralteten oder wid

## 3. Was bedeutet es, wenn Daten persistent und konsistent gespeichert werden?

*stoff · Fundstelle richtig · Ähnlichkeit 0.847 · Claude*

**Persistent** bedeutet, dass die Daten dauerhaft gespeichert bleiben und nicht nur vorübergehend im Arbeitsspeicher liegen. Sie müssen also auch nach dem Beenden von Programmen oder dem Ausschalten des Systems verfügbar sein. Die Daten werden auf einem dauerhaften Speichermedium wie einer Festplatte abgelegt [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2; Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

**Konsistent** (widerspruchsfrei) bedeutet, dass die Daten keine Widersprüche enthalten. Gleiche Informationen müssen also übereinstimmen [Grundlegende Definitionen, 00:00:18 - 00:01:15, Folie 2]. Die Vorlesung nennt dafür folgende Mechanismen:

- **Vermeidung von Redundanzen:** Werden Daten mehrfach gespeichert, können sie bei Änderungen inkonsistent werden. Dann entstehen Datenbank-Anomalien, also veraltete oder widersprüchliche Informationen [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].
- **Transaktionsmanager:** Er prüft, ob zusammenhängende Befehle vollständig und korrekt ausgeführt werden. Schlägt ein Teil fehl, wird alles rückgängig gemacht [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].
- **Lock-Manager:** Er verhindert, dass mehrere Nutzer oder Programme gleichzeitig dieselben Daten ändern [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].
- **Recovery-Manager:** Er sorgt dafür, dass sich das System nach einem Fehler, etwa einem Stromausfall, wieder in einen korrekten Zustand versetzen kann [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6].

Die Ausschnitte erläutern nicht im Detail, wie diese Mechanismen intern umgesetzt werden.

## 4. Was ist der Unterschied zwischen einer Entität, einem Entitätstyp und einem Attribut? Kannst du mir das anhand einer Studentendatenbank erklären?

*stoff · Fundstelle richtig · Ähnlichkeit 0.898 · Claude*

**Kurz gesagt:** Der Entitätstyp ist die Klasse bzw. die Tabelle, die Entität ist ein einzelnes Objekt bzw. eine Zeile, und das Attribut ist eine Eigenschaft bzw. eine Spalte.

**Entitätstyp (Entitätsklasse):** Er beschreibt eine Klasse gleichartiger Objekte, in der Datenbank also eine Tabelle. Im Beispiel ist das der Entitätstyp **Student** [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4].

**Entität (Tupel, Datensatz):** Sie ist ein konkretes, eindeutig identifizierbares Objekt des Typs, also eine einzelne Tabellenzeile. Die Zeile *26120 | Fichte* ist eine Entität des Typs Student [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19].

**Attribut:** Es ist eine Eigenschaft der Entität und entspricht einer Spalte. Beim Studenten sind das **MatrNr** und **Name** [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19]. Die Matrikelnummer ist hier der Primärschlüssel, der jede Entität eindeutig identifiziert [Grundlegende Definitionen, 00:06:41 - 00:07:43, Folie 7].

**Zusammenfassung am Beispiel Studentendatenbank:**

| Begriff | Im Beispiel | Tabellen-Sicht |
|---|---|---|
| Entitätstyp | Student | Tabelle „Student“ |
| Entität | (26120, Fichte) | eine Zeile |
| Attribut | MatrNr, Name | eine Spalte |

Der Entitätstyp legt also fest, welche Attribute ein Student hat. Jede einzelne Entität füllt diese Attribute mit konkreten Werten, z. B. *Name = Fichte*.

## 5. Wie unterscheiden sich das konzeptuelle, das logische und das physische Datenbankschema voneinander?

*stoff · Fundstelle richtig · Ähnlichkeit 0.886 · Claude*

Die drei Schemata unterscheiden sich in ihrem Detailgrad und ihrer Abhängigkeit von einem konkreten Datenbanksystem:

**1. Konzeptuelles Schema (fachlicher Entwurf)**
Es ist das Ergebnis der Analyse eines Ausschnitts der realen Welt. Erfasst werden die relevanten Objekte, ihre Eigenschaften und Beziehungen. Man nennt es auch semantisches Datenmodell (SDM). Es entspricht dem fachlichen Modell aus der objektorientierten Analyse. [Grundlegende Definitionen, 00:09:50 - 00:10:27, Folie 11]

**2. Logisches Schema (Designphase)**
Das konzeptuelle Schema wird auf ein logisches Schema abgebildet. Es wird um datentechnische Angaben wie Feldformate, Feldlängen und Datentypen erweitert. Außerdem muss es den Regeln des verwendeten DBMS folgen, meist dem relationalen Modell mit Tabellen, Spalten und Schlüsseln. Es entspricht dem technischen Modell der Designphase (OOD). [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12]

**3. Physisches Schema (Implementierung)**
Das logische Schema wird in der Syntax des konkreten DBMS formuliert, etwa in SQL. Das Ergebnis ist das physische Schema. Es ist die Grundlage dafür, dass die Datenbank technisch erzeugt und befüllt werden kann. Dieser Schritt entspricht der Implementierungsphase in der Softwareentwicklung. [Grundlegende Definitionen, 00:10:27 - 00:11:23, Folie 12]

**Kurz gesagt:** Vom konzeptuellen über das logische zum physischen Schema wird das Modell schrittweise technischer: Zuerst kommt die fachliche Sicht, dann die datentechnische, DBMS-unabhängige Struktur und zuletzt die DBMS-spezifische Umsetzung.

## 6. Warum haben Datenmodelle meistens eine längere Lebensdauer als die Software, die darauf zugreift?

*stoff · Fundstelle richtig · Ähnlichkeit 0.897 · Claude*

Datenmodelle sind meist langlebiger als die Software, weil Daten auch dann weiter genutzt werden, wenn die Programme, die sie ursprünglich verarbeitet haben, ersetzt oder veraltet sind. Es gilt der Grundsatz „Daten sind stabil, Funktionen sind es nicht“ [Grundlegende Definitionen, 00:09:17, Folie 10].

Daraus folgt, dass Daten nicht einer einzelnen Anwendung gehören sollten. Sie sollten allen Anwendungen zur Verfügung stehen, die sie benötigen [Grundlegende Definitionen, 00:09:17, Folie 10].

## 7. Was ist der Unterschied zwischen Selektion und Projektion in der Relationenalgebra?

*stoff · Fundstelle richtig · Ähnlichkeit 0.903 · Claude*

**Projektion** wählt bestimmte **Spalten** einer Relation aus. **Selektion** wählt bestimmte **Zeilen** aus, nämlich die, die einem Auswahlkriterium entsprechen [Grundlegende Definitionen, 00:07:43 - 00:08:36, Folie 8].

Beide Operationen gehören zu den sechs Grundoperationen der Relationenalgebra, die auf Folie 8 aufgeführt sind.

## 8. Wie hängen SQL und die CRUD-Operationen zusammen? Welche SQL-Befehle entsprechen den einzelnen Operationen?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.897 · Claude*

**Zusammenhang:** CRUD beschreibt die vier Grundoperationen persistenter Speicher: Create (Datensatz anlegen), Read (auslesen), Update (aktualisieren) und Delete (löschen) [Grundlegende Definitionen, 00:14:19 - 00:14:55, Folie 17]. SQL ist die Datenbanksprache, mit der man in relationalen Datenbanken Datenstrukturen definiert sowie Datenbestände einfügt, verändert, löscht und abfragt [Grundlegende Definitionen, 00:13:17 - 00:13:44, Folie 15]. SQL bietet also die Befehle, mit denen sich die CRUD-Operationen auf relationalen Daten ausführen lassen.

**Zuordnung laut Vorlesung:**
- **Create** entspricht dem **Einfügen** neuer Daten [Folie 15, 00:13:17 - 00:13:44]
- **Read** entspricht dem **Abfragen** von Datenbeständen [Folie 15, 00:13:17 - 00:13:44]
- **Update** entspricht dem **Verändern** von Daten [Folie 15, 00:13:17 - 00:13:44]
- **Delete** entspricht dem **Löschen** von Daten [Folie 15, 00:13:17 - 00:13:44]

**Einordnung in die Architektur:** CRUD-Operationen werden häufig über eine Persistenz-Schicht umgesetzt, die zwischen Programmcode und Datenbank liegt [Folie 17, 00:14:19 - 00:14:55]. Aufrufe starten in der Benutzungsoberfläche, durchlaufen die Ebenen und werden erst in der Persistenz-Schicht tatsächlich ausgeführt, wo der direkte Datenbankzugriff stattfindet [Folie 18, 00:14:55 - 00:15:36].

**Nicht behandelt:** Die konkreten SQL-Schlüsselwörter zu den vier Operationen werden in den Ausschnitten nicht genannt.

## 9. Wenn ich mein Datenbankmanagementsystem wechsle, muss ich dann mein komplettes Datenmodell neu erstellen?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.866 · Claude*

Die Ausschnitte beantworten die Frage nur teilweise.

Laut Vorlesung legt das DBMS das zugrunde liegende Datenbankmodell fest, zum Beispiel das relationale Modell [Grundlegende Definitionen, 00:02:15 - 00:02:57, Folie 5]. Gleichzeitig hängen Funktionalität und Geschwindigkeit des Systems stark vom DBMS ab. Datenmodelle sind zudem in der Regel deutlich langlebiger als Software: „Daten sind stabil, Funktionen sind es nicht“. Daten werden also weiter genutzt, wenn die Software ersetzt wird [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10].

Ob und in welchem Umfang das Datenmodell beim Wechsel des DBMS neu erstellt oder angepasst werden muss, wird in den Ausschnitten nicht behandelt.

## 10. Woher weiß ich bei der Erstellung eines ER-Diagramms, ob etwas ein eigener Entitätstyp oder nur ein Attribut sein sollte?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Die Ausschnitte beantworten diese Frage nur teilweise.

**Was die Vorlesung zu Entitätstyp und Attribut sagt:**
- Ein **Entitätstyp** ist eine Klasse von individuell identifizierbaren Objekten [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4].
- Ein **Attribut** ist eine Eigenschaft, die im Kontext zu einer Entität steht, etwa ein Name oder eine Nummer [Datenmodellierung mit ERD, 00:01:46 - 00:02:39, Folie 4].

**Was daraus im Beispiel folgt:** Im Beispiel Mitarbeiter und Projekt sind beide Entitätstypen. Projekt hat eigene Attribute (Projektnummer, Name, Datum, Budget) und steht in einer Beziehung zu Mitarbeiter (1:N) [Datenmod

## 11. Warum braucht man bei einer N:M-Beziehung eigentlich eine zusätzliche Tabelle?

*stoff · Fundstelle richtig · Ähnlichkeit 0.863 · Claude*

Eine N:M-Beziehung lässt sich in relationalen Datenbanken nicht direkt abbilden. Sie wird deshalb über eine dritte Tabelle, die Verbindungstabelle, realisiert [Datenmodellierung mit ERD, 00:09:16, Folie 14].

Die Verbindungstabelle enthält die Primärschlüssel beider Tabellen als Fremdschlüssel. Zusammen bilden sie ihren zusammengesetzten Primärschlüssel [Datenmodellierung mit ERD, 00:11:26, Folie 17]. Dadurch wird aus der N:M-Beziehung technisch gesehen zwei 1:N-Beziehungen [Datenmodellierung mit ERD, 00:09:16, Folie 14].

Zusätzlich kann die Verbindungstabelle eigene Attribute speichern, die zur Beziehung selbst gehören, etwa ein Anmelddatum oder eine Rollenbezeichnung [Datenmodellierung mit ERD, 00:11:26, Folie 17].

Nicht behandelt wird in den Ausschnitten, warum genau eine direkte Abbildung scheitert, also welche konkreten Probleme ein Fremdschlüssel in einer der beiden Tabellen verursachen würde.

## 12. Was ist der Unterschied zwischen einem Primärschlüssel, einem Fremdschlüssel und einem Schlüsselkandidaten?

*stoff · Fundstelle fehlt/falsch · Ähnlichkeit 0.904 · Claude*

**Schlüsselkandidat:** Ein Attribut oder eine Attributkombination, die einen Datensatz eindeutig identifiziert und prinzipiell als Primärschlüssel infrage kommt. Eine Tabelle kann mehrere solcher Kandidaten haben. [Daten

## 13. Warum sollte man eine 1:1-Beziehung möglichst vermeiden und wann wäre sie trotzdem sinnvoll?

*stoff · Fundstelle richtig · Ähnlichkeit 0.861 · Claude*

Eine 1:1-Beziehung sollte vermieden werden, weil die Informationen meist in einer einzigen Tabelle untergebracht werden können [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].

Sinnvoll ist sie in zwei Fällen:
- **Komplexität:** Eine Tabelle wird aufgeteilt, weil sie sonst zu umfangreich wird [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12].
- **Zugriffsrechte:** Ein Teil der Daten wird aus Gründen des Datenschutzes isoliert [Datenmodellierung mit ERD, 00:07:57 - 00:08:20, Folie 12]. Im Vortrag werden außerdem Performance-Gründe genannt [Datenmodellierung mit ERD, 00:07:57 - 00:08:20].

## 14. Wie würde ich eine Datenbank modellieren, in der Studierende mehrere Vorlesungen besuchen und für jede Vorlesung eine individuelle Note erhalten?

*stoff · Fundstelle richtig · Ähnlichkeit 0.887 · Claude*

Die Vorlesungen behandeln den Teil mit den mehreren Vorlesungen pro Studierendem:

- **Entitäten:** Student (Primärschlüssel MatrNr) und Vorlesung (Primärschlüssel VorlNr) [Datenmodellierung mit ERD, 00:13:24 - 00:14:25, Folie 19].
- **Beziehung „hört“:** Ein Student kann mehrere Vorlesungen hören, und eine Vorlesung kann von mehreren Studierenden besucht werden. Es handelt sich also um eine N-zu-M-Beziehung [Datenmodellierung mit ERD, 00:14:25 - 00:15:35, Folie 19].
- **Umsetzung:** Eine N-zu-M-Beziehung wird durch eine eigenständige Relationstabelle realisiert, hier mit den Spalten MatrNr und VorlNr [Datenmodellierung mit ERD, 00:14:25 - 00:15:35, Folie 19]. Beispiel: Fichte (26120) hört die Vorlesungen 5001 und 5045 [Datenmodellierung mit ERD, 00:15:36 - 00:16:24, Folie 19].

Zur individuellen Note pro Vorlesung enthalten die Ausschnitte keine Angaben. Dort wird nur die Relationstabelle mit zwei Attributen gezeigt, nicht, wie eine Note z

## 15. Was ist ein schwacher Entitätstyp und warum kann dieser nicht unabhängig von einem starken Entitätstyp existieren?

*stoff · Fundstelle richtig · Ähnlichkeit 0.917 · Claude*

**Schwacher Entitätstyp:** Ein schwacher Entitätstyp kann nicht allein durch seine eigenen Attribute identifiziert werden. Er braucht einen Fremdschlüssel, der auf den Primärschlüssel eines starken Entitätstyps verweist. Zusammen mit seinen eigenen Attributen bildet dieser Fremdschlüssel den Primärschlüssel. Im Diagramm wird der schwache Entitätstyp durch eine doppelte Umrahmung gekennzeichnet. [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20]

**Warum er nicht ohne den starken Entitätstyp existieren kann:** Die Verbindung ist existenziell notwendig. Der schwache Entitätstyp ist logisch und funktional an den starken gebunden, also von ihm abhängig. Der starke Entitätstyp ist ihm deshalb übergeordnet. [Datenmodellierung mit ERD, 00:16:24 - 00:17:35, Folie 20]

**Vergleich aus der Objektorientierung:** Das Prinzip ähnelt der Komposition, bei der ein Teil nur zusammen mit seinem Ganzen bestehen kann. Auch einer Vererbungshierarchie lässt sich die Beziehung vergleichen: Eine Unterklasse ergibt ohne ihre Oberklasse keinen Sinn. [Datenmodellierung mit ERD, 00:17:35 - 00:17:55, Folie 20]

## 16. Was passiert mit den Bestellungen eines Kunden, wenn ich den Kunden aus der Datenbank lösche? Welche Möglichkeiten habe ich dabei?

*stoff · Fundstelle richtig · Ähnlichkeit 0.855 · Claude*

Die Ausschnitte beantworten nur einen Teil Ihrer Frage. Zu Bestellungen selbst steht darin nichts. Allgemein gilt aber: Das Verhalten beim Löschen wird über den Fremdschlüssel festgelegt. Mit **ON DELETE** legen Sie fest, was passieren soll, wenn ein Eintrag in der referenzierten Eltern-Tabelle gelöscht wird, auf den sich Fremdschlüssel in der Kind-Tabelle beziehen [Datenmodellierung mit ERD, 00:23:06 - 00:23:58, Folie 28]. Übertragen auf Ihren Fall wären der Kunde die Eltern-Tabelle und die Bestellungen die Kind-Tabelle.

Als Aktionen werden dort vier Möglichkeiten genannt: **CASCADE**, **SET NULL**, **NO ACTION** und **RESTRICT** [Datenmodellierung mit ERD, 00:23:06 - 00:23:58, Folie 28]. Was genau mit den Bestellungen bei jeder Aktion passiert, wird in den Ausschnitten nicht erklärt; das folgt laut Vorlesung auf den nächsten Folien, die mir hier nicht vorliegen.

Eine verwandte Aussage gibt es im Bankbeispiel: Wird ein Kunde gelöscht, müssen die zugehörigen Konten und Depots ebenfalls gelöscht werden [Datenmodellierung mit UML, 00:01:58 - 00:02:26, Folie 6]. Das ist eine fachliche Regel, keine Aussage zu Bestellungen oder zu den SQL-Aktionen.

Wie genau Bestellungen bei einer Löschung behandelt werden, lässt sich aus den bereitgestellten Ausschnitten nicht ableiten.

## 17. Kann eine Tabelle gleichzeitig mehrere Fremdschlüssel besitzen, die auf dieselbe Tabelle verweisen? Wie würde man beispielsweise eine Vorgesetztenbeziehung modellieren?

*stoff · Fundstelle richtig · Ähnlichkeit 0.899 · Claude*

**Ja.** Die Vorlesung zeigt das am Beispiel einer reflexiven N:M-Beziehung, also einer Beziehung innerhalb derselben Tabelle. Dort wird eine eigene Verknüpfungstabelle benötigt, die **zwei Fremdschlüssel** enthält, die beide auf dieselbe Tabelle verweisen, hier die Personaltabelle [Datenmodellierung mit ERD, 00:12:27 - 00:13:24, Folie 18].

**Modellierung der Vorgesetztenbeziehung (IstVorgesetzterVon):**

- Die Tabelle **Personal** enthält die Mitarbeitenden mit ihrer Personalnummer, Vorname und Nachname.
- Die Tabelle **IstChefVon** hat zwei Spalten, **Vorgesetzter** und **Untergebener**. Beide sind Fremdschlüssel auf die Spalte Personalnummer in Personal.
- Die Kombination aus Vorgesetzter und Untergebener bildet den zusammengesetzten Primärschlüssel von IstChefVon.

Die Grundregel dahinter ist, dass eine N:M-Beziehung über eine Verknüpfungstabelle abgebildet wird, deren Primärschlüssel aus den Primärschlüsseln der beteiligten Tabellen als Fremdschlüssel besteht [Datenmodellierung mit ERD, 00:11:26 - 00:12:27, Folie 17]. Bei einer reflexiven Beziehung sind beide Partner eben dieselbe Tabelle.

Die Ausschnitte enthalten keine Aussage darüber, wann eine Vorgesetztenbeziehung stattdessen als 1:N-Beziehung mit einem Fremdschlüssel direkt in Personal modelliert würde.

## 18. Was unterscheidet die Chen-Notation von der Krähenfußnotation und kann man mit beiden dieselben Sachverhalte darstellen?

*stoff · Fundstelle richtig · Ähnlichkeit 0.867 · Claude*

**Unterschiede der Notationen:**

- **Chen-Notation:** Entitäten werden als Rechtecke dargestellt, Beziehungen als Raute. Die Kardinalitäten stehen direkt an den Linien, etwa als „1“ oder „N“ [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23].
- **Krähenfuß-Notation (Martin):** Sie verwendet spezielle Symbole an den Linienenden: ein kleiner Kreis steht für optional, ein senkrechter Strich für genau 1 und ein Krähenfuß für „viele“ [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23]. Die Krähenfüße dienen dabei der Darstellung von Beziehungstypen und Kardinalitäten [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22].

**Können beide denselben Sachverhalt darstellen?**

Ja. Die Vorlesung zeigt genau denselben Sachverhalt in mehreren Notationen. Dabei sollen sich Entitäten, Beziehungen und Kardinalitäten in allen Darstellungsformen wiederfinden lassen [Datenmodellierung mit ERD, 00:19:24 - 00:20:34, Folie 23]. Der Unterschied liegt also nur in der grafischen Darstellung, nicht im Inhalt.

Als Beispiel dient die Beziehung „Ein Mitarbeiter kann mehrere Projekte leiten, aber ein Projekt wird von genau einem Mitarbeiter geleitet“ (1:N). Bei ER-Diagrammen müssen beide Seiten einer Beziehung angegeben

## 19. Warum muss man Datenbanken überhaupt normalisieren? Was wäre so schlimm daran, alles in einer großen Tabelle zu speichern?

*stoff · Fundstelle richtig · Ähnlichkeit 0.890 · Claude*

In einer einzigen großen Tabelle entstehen **Redundanzen**, also mehrfach gespeicherte Daten. Das hat drei Probleme:

- **Inkonsistenzen:** Ändern sich Daten, etwa die Adresse eines Kunden, müssen alle Vorkommen angepasst werden. Geschieht das nicht vollständig, werden die Daten nur teilweise geändert und können widersprüchlich werden [Normalisierung und Normalformen, 00:00:24, Folie 2].
- **Datenbank-Anomalien:** Die doppelten Daten können veraltet oder widersprüchlich sein [Normalisierung und Normalformen, 00:00:24, Folie 2].
- **Unnötiger Speicherplatz:** Mehrfach gespeicherte Daten belegen unnötig Speicher [Normalisierung und Normalformen, 00:00:24, Folie 2].

Normalisierung zielt deshalb darauf ab, Attribute auf mehrere Relationen aufzuteilen, sodass keine vermeidbaren Redundanzen mehr bestehen [Normalisierung und Normalformen, 00:00:24, Folie 2].

Der Preis dafür ist, dass mehr Tabellen entstehen, die über Primär- und Fremdschlüssel verbunden sind. Dadurch werden Abfragen komplexer [Normalisierung und Normalformen, 00:13:07, Folie 23].

## 20. Kannst du mir den Unterschied zwischen der ersten, zweiten und dritten Normalform anhand eines einfachen Beispiels erklären?

*stoff · Fundstelle richtig · Ähnlichkeit 0.865 · Claude*

**Kurz gesagt:** Jede Normalform baut auf der vorherigen auf. Die Ausschnitte erklären 2NF und 3NF, die Definition der 1NF fehlt dagegen.

**1. Normalform (1NF):** Die Ausschnitte definieren die 1NF nicht. Sie wird nur als Voraussetzung der 2NF genannt: Die 2NF setzt voraus, dass sich der Relationstyp bereits in der 1NF befindet [Normalisierung und Normalformen, 00:05:43, Folie 9].

**2. Normalform (2NF):** Jedes Nichtschlüsselattribut muss vollständig vom gesamten Primärschlüssel abhängen. Besteht der Primärschlüssel aus zwei Spalten, darf ein Attribut nicht nur von einer dieser Spalten abhängen. Das wäre eine partielle Abhängigkeit [Normalisierung und Normalformen, 00:05:43, Folie 9]. Ein konkretes Beispiel zur 2NF enthalten die Ausschnitte nicht.

**3. Normalform (3NF):** Die 3NF setzt die 2NF voraus und verbietet zusätzlich transitive Abhängigkeiten. Kein Nichtschlüsselattribut darf von einem anderen Nichtschlüsselattribut abhängen. Alle Werte sollen direkt vom Primärschlüssel abhängen [Normalisierung und Normalformen, 00:10:08, Folie 17].

**Beispiel (Verletzung der 3NF):** In einer Kundentabelle mit der Kundennummer als Primärschlüssel stehen Kundentyp, Name bzw. Firmenname und Anschrift

## 21. Was bedeutet es, dass ein Attribut atomar sein muss? Darf ich mehrere Telefonnummern in einer einzigen Zelle speichern?

*stoff · Fundstelle richtig · Ähnlichkeit 0.859 · Claude*

**Atomar** bedeutet, dass jeder Wert einzeln in einem Datenfeld steht. Eine Tabelle erfüllt die Erste Normalform (1NF), wenn alle Datenfelder atomar sind. Es gibt also keine Listen in einer Zelle und keine zusammengesetzten Felder. Stattdessen bekommt jede Information ihre eigene Spalte, etwa Straße, Hausnummer, Postleitzahl und Ort getrennt ([Normalisierung und Normalformen, 00:03:09, Folie 6]). Ein konkreter einzelner Wert in einem Feld heißt Skalarwert ([Grundlegende Definitionen, 00:06:41, Folie 7]).

**Zu deiner Frage:** Mehrere Telefonnummern in einer einzigen Zelle zu speichern, widerspricht dem Prinzip der Atomarität. Die Vorlesung nennt ausdrücklich „keine Listen in einer Zelle“ ([Normalisierung und Normalformen, 00:03:09, Folie 6]). Ob du die Nummern in separaten Spalten oder in einer eigenen Tabelle speicherst, wird in den Ausschnitten nicht konkret behandelt. Die Regel legt aber nahe, dass jede Nummer einen eigenen Wert in einem eigenen Feld bekommen muss.

Die Vorlesung behandelt Telefonnummern als Beispiel nicht direkt. Die Schlussfolgerung ergibt sich aus der allgemeinen Regel zur Atomarität.

## 22. Was ist der Unterschied zwischen einer partiellen und einer transitiven Abhängigkeit?

*stoff · Fundstelle richtig · Ähnlichkeit 0.852 · Claude*

Die Ausschnitte erklären nur die **transitive Abhängigkeit**. Die **partielle Abhängigkeit** wird darin nicht behandelt.

**Transitive Abhängigkeit:** Ein Nichtschlüsselattribut hängt nicht direkt vom Primärschlüssel ab, sondern indirekt über ein anderes Nichtschlüsselattribut. Im Beispiel Kunde ist es so: Ob ein Name oder ein Firmenname existiert, hängt vom Kundentyp ab und nicht vom Primärschlüssel Kundennummer [Normalisierung und Normalformen, 00:10:43 - 00:11:15, Folie 18]. Diese indirekte Abhängigkeit verletzt die dritte Normalform. Die Lösung besteht darin, Privatkunde und Geschäftskunde in eigene Tabellen auszulagern, die über die Kundennummer verbunden sind [Normalisierung und Normalformen, 00:11:15 - 00:11:46, Folie 19].

**Partielle Abhängigkeit:** Die Ausschnitte nennen die 2NF nur im Folientitel („2NF -> 3NF“), definieren aber nicht, was eine partielle Abhängigkeit ist.

Nicht behandelt wird also die Definition der partiellen Abhängigkeit, die in den vorliegenden Ausschnitten fehlt. Sie steht vermutlich im Teil zur zweiten Normalform.

## 23. Wenn meine Tabelle nur einen einfachen Primärschlüssel besitzt und bereits in der ersten Normalform ist, befindet sie sich dann automatisch in der zweiten Normalform?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.908 · Claude*

Ja, in diesem Fall ist die Tabelle automatisch in der 2NF. Die Vorlesung nennt diese Schlussfolgerung zwar nicht ausdrücklich, sie folgt aber direkt aus der Definition.

Die 2NF verlangt, dass sich eine Tabelle in der 1NF befindet und jedes Nichtschlüsselattribut vom **vollen** Primärschlüssel abhängt, nicht nur von einem Teil davon [Normalisierung und Normalformen, 00:05:43, Folie 9]. Eine partielle Abhängigkeit kann nur bei einem zusammengesetzten Schlüssel auftreten, also wenn Attribute nur von einem Teil des Schlüssels abhängen. Die Vorlesung erklärt dies am Beispiel eines Schlüssels aus zwei Spalten [Normalisierung und Normalformen, 00:05:43, Folie 9] und [Normalisierung und Normalformen, 00:06:04, Folie 10]. Besteht der Primärschlüssel nur aus einem Attribut, gibt es keinen echten Teil davon, von dem eine partielle Abhängigkeit ausgehen könnte. Die 2NF-Bedingung ist daher erfüllt, sobald die Tabelle in der 1NF ist.

Für die Praxis heißt das: Bei einfachem Primärschlüssel genügt die 1NF, damit auch die 2NF gilt. Für die Prüfung auf 3NF müsstest du weiterhin untersuchen, ob Nichtschlüsselattribute transitiv voneinander abhängen [Normalisierung und Normalformen, 00:10:08, Folie 17].

## 24. Welche konkreten Probleme können entstehen, wenn die Adresse eines Kunden bei jeder seiner Bestellungen erneut gespeichert wird?

*stoff · Fundstelle richtig · Ähnlichkeit 0.862 · Claude*

Wenn die Adresse eines Kunden bei jeder Bestellung erneut gespeichert wird, entstehen vor allem diese Probleme:

1. **Redundanz:** Dieselben Adressdaten liegen mehrfach vor. Das belegt unnötig Speicherplatz. [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2]

2. **Inkonsistenz bei Änderungen:** Ändert sich die Adresse, müssten alle Vorkommen angepasst werden. Geschieht das nicht vollständig, sind die Daten teilweise veraltet oder widersprüchlich. Man spricht dann von Datenbank-Anomalien. [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2]

3. **Verletzung der dritten Normalform:** Die Adressdaten hängen nicht direkt vom Primärschlüssel der Bestelltabelle ab, sondern bilden ein eigenes Datenobjekt. Dass sie mehrfach auftauchen, führt zu Redundanz und verletzt die 3NF. [Normalisierung und Normalformen, 00:11:46 - 00:12:11, Folie 20]

**Lösungsansatz:** Eine zentrale Adress-Tabelle, auf die Kunden und Bestellungen nur noch über eine Adress-ID verweisen. So wird jede Adresse nur einmal gespeichert. [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21]

Die Vorlesung behandelt keine weiteren konkreten Folgen, etwa für Auswertungen oder Auftragshistorien.

## 25. Wenn ich alle Tabellen normalisiere und dadurch immer mehr Tabellen entstehen, wird meine Datenbank dann nicht irgendwann langsamer?

*stoff · Fundstelle richtig · Ähnlichkeit 0.884 · Claude*

Die Ausschnitte sagen, dass Normalisierung zu mehr Tabellen führt, die über Primär- und Fremdschlüssel verbunden sind. Dadurch werden Abfragen komplexer [Normalisierung und Normalformen, 00:13:07, Folie 23]. Eine ausdrückliche Aussage, dass die Datenbank insgesamt langsamer wird, gibt es nicht.

Als Kompromiss wird die dritte Normalform genannt. Sie gewährleistet laut Vorlesung Konsistenz und Effizienz, ohne die Performance unnötig zu belasten, und ist für die meisten Anwendungen ausreichend [Normalisierung und Normalformen, 00:13:07, Folie 23]. Man muss also nicht zwingend bis zur höchsten Normalform gehen.

Der Grund für die Normalisierung ist die Vermeidung von Redundanzen und Anomalien. Redundante Daten können bei Änderungen inkonsistent werden, und mehrfache Speicherung belegt unnötig Speicherplatz [Normalisierung und Normalformen, 00:00:24, Folie 2].

Nicht behandelt wird in den Ausschnitten, wie stark sich die zusätzlichen Joins tatsächlich auf die Abfragezeit auswirken, und welche Maßnahmen (etwa Indizes) dagegen helfen.

## 26. In der Vorlesung wurde erwähnt, dass man die zweite Normalform teilweise schon durch die Erstellung eines ER-Diagramms erreicht. Bedeutet das, dass ein gutes ER-Diagramm die Normalisierung überflüssig macht?

*stoff · Fundstelle richtig · Ähnlichkeit 0.886 · Claude*

Die Vorlesung sagt nicht, dass Normalisierung durch ein ER-Diagramm überflüssig wird. Sie sagt, dass die zweite Normalform (2NF) **meistens** schon indirekt erreicht wird, wenn man mit der Erstellung eines ER-Diagramms beschäftigt ist [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9]. „Meistens“ heißt also: nicht immer. Die 2NF verlangt, dass jedes Nicht-Schlüssel-Attribut vom **gesamten** Primärschlüssel abhängt und nicht nur von einem Teil davon [Normalisierung und Normalformen, 00:05:43 - 00:06:04, Folie 9].

Ob ein gutes ER-Diagramm die Normalisierung insgesamt, also auch die höheren Normalformen, ersetzen kann, wird in den Ausschnitten nicht behandelt.

## 27. Gibt es Situationen, in denen es sinnvoll ist, bewusst gegen eine Normalform zu verstoßen, beispielsweise bei einem Data Warehouse?

*teilweise · ABGELEHNT · Ähnlichkeit 0.854 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind die nullte Normalform als unnormalisierte Tabelle [Normalisierung und Normalformen, 00:01:50 - 00:02:20, Folie 4] sowie die Auslagerung von Adressen in eine eigene Tabelle zur Vermeidung doppelter Daten im Übergang von 2NF zu 3NF [Normalisierung und Normalformen, 00:12:11 - 00:12:37, Folie 21].

## 28. Warum verwendet man bei der Datenmodellierung UML-Klassendiagramme, obwohl UML eigentlich auch zur Softwaremodellierung gedacht ist?

*stoff · Fundstelle richtig · Ähnlichkeit 0.894 · Claude*

Die Ausschnitte beantworten die Frage nur teilweise. Sie nennen mehrere Gründe, warum UML-Klassendiagramme für die Datenmodellierung genutzt werden, erklären aber nicht ausdrücklich, warum das trotz des Softwarefokus von UML sinnvoll ist.

**Was die Vorlesung nennt:**

- **Fokus auf Daten statt Verhalten:** Für die Datenmodellierung werden Klassendiagramme verwendet, bei denen Operationen und Methoden unbedeutend sind. Interessant sind ausschließlich Klassenattribute und deren Beziehungen [Datenmodellierung mit UML, 00:00:00 - 00:00:53, Folie 2].
- **Umsetzbarkeit:** Die Attribute werden mit Java-Datentypen wie `int`, `String`, `Date` oder `BigDecimal` versehen. Das soll die spätere Umsetzung in Java oder relationalen Datenbanken erleichtern [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].
- **Standard:** UML-Klassendiagramme gelten heute als Standard zur Modellierung von Datenstrukturen. ISO-Normen empfehlen sie als zeitgemäßen Ersatz für klassische ER-Diagramme [Datenmodellierung mit ERD, 00:17:55 - 00:19:08, Folie 22].

**Was nicht behandelt wird:** Eine ausdrückliche Begründung, warum die eigentlich für Software gedachte UML für Datenmodelle trotzdem geeignet ist, wird in den Ausschnitten nicht gegeben. Man kann allerdings vermuten, dass der Grund in der Langlebigkeit der Daten liegt: Datenmodelle überdauern oft die Software, und Daten sollen mehreren Anwendungen zur Verfügung stehen [Grundlegende Definitionen, 00:09:17 - 00:09:49, Folie 10]. Diese Verbindung zieht die Vorlesung in den Ausschnitten jedoch nicht selbst.

## 29. Was ist der Unterschied zwischen einer Assoziation, einer Aggregation und einer Komposition?

*stoff · Fundstelle fehlt/falsch · Ähnlichkeit 0.890 · Claude*

Die Vorlesungen behandeln Aggregation und Komposition als Teil-Ganzes-Beziehungen. Die Assoziation wird nur über Navigierbarkeit und Assoziationsklassen erklärt.

- **Assoziation:** Eine Beziehung zwischen Klassen. Ist sie navigierbar, können Objekte von A auf Objekte von B zugreifen, wozu A eine Referenz auf B braucht [Datenmodellierung mit UML, 00:02:26 - 00:03:20, Folie 7]. Hat die Verbindung eigene Attribute, modelliert man sie als Assoziationsklasse [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].
- **Aggregation:** Eine Teil-Ganzes-Beziehung, bei der das Teil auch ohne das Ganze existieren kann. Beispiele sind Übungsgruppe und Studenten sowie Dreieck und Pun

## 30. Ich verstehe die Multiplizitäten nicht ganz. Was ist der Unterschied zwischen 0..*, 1..* und 0..1?

*stoff · Fundstelle richtig · Ähnlichkeit 0.873 · Claude*

Die drei Multiplizitäten unterscheiden sich darin, **wie viele Objekte** auf der anderen Seite der Assoziation mindestens und höchstens vorkommen dürfen:

- **0..\*** (Kann-Assoziation): Ein Objekt kann mit beliebig vielen anderen Objekten verbunden sein, es müssen aber auch keine sein. Die Vorlesung nennt dafür „0 bis beliebig viele“ [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4].

- **1..\*** (Muss-Assoziation): Ein Objekt muss mit mindestens einem anderen Objekt verbunden sein, nach oben ist die Anzahl offen. Die Vorlesung spricht von Kombinationen wie „3 bis Stern“, die verpflichtende Beziehungen angeben [Datenm

## 31. Was bedeutet die Navigierbarkeit einer Assoziation und welchen Einfluss hat sie auf die spätere Implementierung?

*stoff · Fundstelle richtig · Ähnlichkeit 0.888 · Claude*

**Navigierbarkeit** gibt an, in welche Richtung eine Assoziation durchlaufen werden kann. Ist eine Assoziation von A nach B navigierbar, können Objekte von A auf Objekte von B zugreifen, aber nicht notwendigerweise umgekehrt [Datenmodellierung mit UML, 00:02:26, Folie 7]. Man unterscheidet:

- **Unspezifiziert:** Es ist keine Aussage über die Richtung getroffen.
- **Einseitig:** Nur eine Seite kann auf die andere zugreifen.
- **Bidirektional:** Beide Seiten können aufeinander zugreifen [Datenmodellierung mit UML, 00:02:26, Folie 7].

**Einfluss auf die Implementierung:**

- **Referenzen:** Jede Navigierbarkeit setzt voraus, dass ein Objekt eine Referenz auf das andere besitzt. Jeder Zugriff erfolgt über einen Methodenaufruf [Datenmodellierung mit UML, 00:02:26, Folie 7].
- **Referenz nur in eine Richtung:** Muss ein K3-Objekt ein K4-Objekt kennen, braucht nur K3 eine Referenz auf K4. Eine Aussage über die Gegenrichtung ist damit nicht getroffen [Datenmodellierung mit UML, 00:03:20, Folie 8].
- **Null möglich:** Die Referenz muss nicht immer belegt sein, sie kann auch `null` sein. Die Kenntnis des anderen Objekts ist dann bereits modelliert [Datenmodellierung mit UML, 00:03:20, Folie 8].
- **Mehrfachbeziehungen:** Kann ein Objekt meh

## 32. Wann benötigt man eine Assoziationsklasse anstelle einer gewöhnlichen Assoziation?

*stoff · Fundstelle richtig · Ähnlichkeit 0.870 · Claude*

Eine Assoziationsklasse benötigt man, wenn die Verbindung zwischen zwei Klassen **eigene Attribute** besitzt. Die Information gehört dann weder zur einen noch zur anderen Klasse, sondern zur Beziehung selbst. Deshalb wird sie in einer eigenen Klasse hinterlegt, die die beiden Objekte verbindet [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

Beispiel aus der Vorlesung: Ein Lieferant liefert ein Produkt mit einem individuellen Rabatt, der von der Menge abhängt. Der Rabatt gehört weder zum Lieferanten noch zum Produkt, sondern zur Verbindung zwischen beiden [Datenmodellierung mit UML, 00:03:59 - 00:04:27, Folie 9].

Eine gewöhnliche Assoziation reicht also aus, wenn die Verbindung nur sagt, dass ein Objekt andere Objekte kennt, ohne eigene Daten zu tragen [Datenmodellierung mit UML, 00:01:14 - 00:01:40, Folie 4].

## 33. Wie würde man einen Kunden modellieren, der entweder Privatkunde oder Geschäftskunde sein kann? Wäre hier eine Vererbung sinnvoll?

*stoff · Fundstelle fehlt/falsch · Ähnlichkeit 0.866 · Claude*



## 34. Wie lässt sich eine Komposition aus einem UML-Klassendiagramm mithilfe von Fremdschlüsseln und Löschregeln in einer relationalen Datenbank umsetzen?

*teilweise · Fundstelle fehlt/falsch · Ähnlichkeit 0.872 · Claude*

Die Ausschnitte behandeln Fremdschlüssel nur bei Beziehungen mit Multiplizität, nicht bei Kompositionen oder Löschregeln:

- **Assoziationen und Multiplizitäten:** Eine Assoziation sagt zunächst nur, dass ein Objekt andere Objekte „kennt“. Die Multiplizität legt fest, wie viele Objekte verknüpft sein können oder müssen [UML-Klassendiagramm mit möglichen Multiplizitäten, 00:01:14 - 00:01:40, Folie 4].
- **1:N-Beziehungen:** Eine N:M-Beziehung besteht technisch aus zwei 1:N-Beziehungen [Kardinalität N:M, 00:09:16 - 00:09:58, Folie 14].
- **Verbindungstabelle bei N:M:** Die Verbindungstabelle enthält die Primärschlüssel beider Tabellen als Fremdschlüssel. Diese bilden zusammen den Primärschlüssel der Verbindungstabelle [Fremdschlüssel N:M, 00:11:26 - 00:12:27, Folie 17]. Zusätzliche, beziehungsspezifische Attribute sind möglich [Datenmodellierung mit ERD, 00:11:26 - 00:12:27].

Nicht behandelt werden in den Ausschnitten die UML-Komposition selbst, ihre Abbildung auf Fremdschlüssel sowie Löschregeln wie CASCADE oder RESTRICT. Die Frage nach der Umsetzung der Komposition mit Löschregeln lässt sich damit anhand der Ausschnitte nicht vollständig beantworten.

## 35. Kann man jede Vererbung aus einem UML-Klassendiagramm auch in einem relationalen Datenbankmodell abbilden?

*teilweise · Fundstelle richtig · Ähnlichkeit 0.881 · Claude*

Die Ausschnitte beantworten diese Frage nur teilweise.

Vererbung wird in den Vorlesungen als Generalisierung bzw. Spezialisierung eingeführt: Die Oberklasse enthält die gemeinsamen Merkmale, die Unterklassen verfeinern oder ergänzen sie, und ein Objekt der Unterklasse „ist ein“ Objekt der Oberklasse. In UML wird dies durch einen Pfeil mit weißer Spitze von der Unterklasse zur Oberklasse dargestellt [Datenmodellierung mit UML, 00:04:50 - 00:05:18, Folie 11]. Außerdem werden UML-Klassendiagramme ausdrücklich verwendet, um die spätere Umsetzung in Java oder relationalen Datenbanken zu erleichtern [Datenmodellierung mit UML, 00:00:53 - 00:01:14, Folie 3].

Nicht behandelt wird, wie eine Vererbungsbeziehung konkret in relationale Tabellen überführt wird und ob dies für jede Vererbung ohne Einschränkungen möglich ist.

## 36. Wann sollte ich lieber ein ER-Diagramm und wann ein UML-Klassendiagramm zur Datenmodellierung verwenden?

*teilweise · Fundstelle fehlt/falsch · Ähnlichkeit 0.902 · Claude*

Die Ausschnitte geben keine feste Entscheidungsregel, aber sie zeigen typische Einsatzbereiche beider Notationen:

**ER-Diagramm**
- Eignet sich für die **konzeptionelle Phase**. Es hilft, Missverständnisse zwischen Anwendern und Entwicklern zu vermeiden, indem es das „Was“ (fachlich-sachliche Gegebenheiten) beschreibt, nicht das „Wie“ [ERD, 00:00:00 - 00:00:57, Folie 2].
- Es dient später als Grundlage für das Design der meist relationalen Datenbank [ERD, 00:00:00 - 00:00:57, Folie 2].
- Es stellt nur die Daten dar, keine Funktionen oder Methoden [ERD, 00:00:57 - 00:01:46, Folie 3].

**UML-Klassendiagramm**
- Gilt heute als **Standard** zur Modellierung von Datenstrukturen und wird in ISO-Normen als zeitgemäßer Ersatz für ER-Diagramme empfohlen [ERD, 00:17:55 - 00:19:08, Folie 22].
- Attribute werden mit Datentypen versehen, z. B. Java-Typen wie `int`, `String`, `Date` oder `BigDecimal`. Das erleichtert die spätere Umsetzung in Java oder relationalen Datenbanken [UML, 00:00:53 - 00:01:14, Folie 3].
- Multiplizitäten und Leserichtungen zeigen, wie Objekte miteinander verknüpft s

## 37. Wie funktioniert eine Vektordatenbank und warum wird sie bei RAG-Systemen in Verbindung mit Large Language Models eingesetzt?

*fremd · richtig abgelehnt · Ähnlichkeit 0.849 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind relationale Datenbanksysteme mit Tabellen [Grundlegende Definitionen, 00:01:40 - 00:02:15, Folie 4], SQL [Grundlegende Definitionen, 00:13:44 - 00:14:19, Folie 16], der Aufbau eines DBMS mit Compiler/Optimizer, Executor und Zugriffssystem [Grundlegende Definitionen, 00:02:58 - 00:04:11, Folie 6] sowie Transaktions-, Lock- und Recovery-Manager [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6]. Zu Vektordatenbanken, Embeddings oder RAG-Systemen steht in den bereitgestellten Ausschnitten nichts.

## 38. Wie funktioniert der CAP-Satz bei verteilten Datenbanksystemen und warum kann man bei einer Netzwerkpartition nicht gleichzeitig vollständige Konsistenz und Verfügbarkeit garantieren?

*fremd · richtig abgelehnt · Ähnlichkeit 0.853 · Claude*

Dazu habe ich in den Vorlesungen nichts gefunden. Verwandte Themen in den Ausschnitten sind der Transaktions- und Lock-Manager, der Recovery-Manager [Grundlegende Definitionen, 00:05:19 - 00:06:31, Folie 6] sowie Datenredundanz und Konsistenz bei der Normalisierung [Normalisierung und Normalformen, 00:00:24 - 00:01:24, Folie 2].

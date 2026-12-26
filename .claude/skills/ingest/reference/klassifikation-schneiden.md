# Wissen einordnen: Zuschnitt, Typ, Form

Was eine Einheit ist, wann sie eine eigene Notiz wird und welchen Typ und welche Form sie hat. Name, Frontmatter und Links regeln `.claude/rules/notiz-*.md`, die Liste der Formen `formen.md`, den Aufbau je Form `templates.md` (beide im Skill `ingest`, Ordner `reference/`). Die Abschnitte 2 bis 4, 7 und 8 stehen in `klassifikation-typ-und-form.md`, Abschnitt 5 in `klassifikation-kerne.md`.

**Stand:** vorläufig übernommen am 2026-11-25 (v8). Der Praxistest steht aus. Wiederholt sich ein Problem, wird die Regel geändert.

Maßstab ist die Quelle. Vorhandene Notizen sind keiner. Namen und Folientitel ("Modell", "Problem", "Algorithmus", "Prinzip") entscheiden nichts.

**Geltung:** Die Regeln zu Zuschnitt und Form gelten für neue Notizen und für alte Notizen, die erstmals migriert werden. Eine Notiz, die schon im neuen Format steht (`form` ist gesetzt), wird nicht allein wegen dieser Regeln neu geschnitten oder umgeformt, und eine Abweichung davon ist bei ihr kein Befund. Das geschieht erst, wenn neuer Quellenstoff sie berührt (Abschnitt 6). Eine bessere Erklärung allein ändert weder Zuschnitt noch Form. Fehlerkorrekturen und andere schon geltende Wiki-Regeln bleiben davon unberührt.

## 1. Ablauf
1. **Schneiden** (Abschnitt 1a). Alle Fragen gelten je Einheit. Für „Kern füllbar“ wird zunächst die naheliegende Form angesetzt. Ändert sie sich in Schritt 2 oder 3, wird der Schnitt erneut geprüft.
2. **Typ** bestimmen.
3. **Gruppe** wählen, dann **Trennfrage**.
4. **Gegenprobe:** Lässt sich der Kern aus der Quelle füllen? Bleibt wichtiger Stoff ohne Platz?
5. **Rückweg:** Bei Zweifel Schnitt, Typ und Nachbarform prüfen. Passt nichts besser, bleibt die nächstliegende Form, und die Abweichung wird gemeldet. Wiederholt sich eine Abweichung, wird das Template geprüft.

**Passen zwei Formen,** wird in dieser Reihenfolge entschieden, bis eine übrig ist:
1. die Trennfrage (Abschnitt 3 oder 4),
2. die Form, deren Kern mehr vom Quellenstoff dieser Einheit trägt,
3. die Form, deren Pflichtteile ohne Fülltext füllbar sind,
4. die Frage: Was soll man damit in einer Aufgabe können?

Die verworfene Form wird gemeldet. Kommt dasselbe Formenpaar wiederholt offen vor, wird eine Trennfrage dafür vorgeschlagen.

**Gemeldet** heißt hier und im Folgenden: Es steht mit dem Namen der Notiz im Bericht des Laufs (`ingest`, `fix`).

**Quellenfehler:** Die Quelle ist Maßstab, auch wenn sie sich irrt oder widerspricht. Ihre Aussage wird ausgewiesen, die Korrektur steht als „Fehler in der Quelle“ dabei (→ Schreibregeln, Herkunft) und wird gemeldet.

## 1a. Schneiden
Eine **Einheit** ist ein Wissensstück, das eine eigene Frage beantwortet.

**Eigener Gehalt** (gilt überall in diesem Abschnitt): Die Quelle liefert über Benennung und Definition hinaus mindestens eine Aussage, die man erklären oder anwenden muss: Begründung, Deutung, Eigenschaft mit Folge, Vorgehen, Aufbau oder Beziehung. Eine bloße Aufzählung, ein Beispiel oder der Zweck allein zählen nicht. Die Länge entscheidet nicht. Was nur eigenes Wissen hergibt, zählt nicht.

Geprüft wird in der Reihenfolge der Stufen. **Die erste Stufe, die etwas festlegt, entscheidet.**

### Stufe 1: Sonderregeln
- **Laufzeit und Korrektheit:** Aussagen über Laufzeit oder Korrektheit **genau eines Verfahrens** bleiben samt Beweis und Folgerungen ein Abschnitt zu diesem Verfahren, auch wenn die Quelle sie als Satz nummeriert.
- **Sätze:** Stellt die Quelle sonst eine Aussage als Satz mit eigener Voraussetzung und Aussage hin, wird sie eine eigene `satz`-Notiz. Das gilt auch für Aussagen über eine ganze Klasse von Verfahren, für mathematische Sätze und für Sätze über Datenstrukturen. Als Satz gilt, was die Quelle als Satz, Proposition, Theorem oder Lemma führt oder ausdrücklich beweist. Eine unbewiesene Bemerkung zählt nicht. Hier zählt ausnahmsweise auch die Bezeichnung.
- **Ausgangsverfahren:** Ein Verfahren, das die Quelle allein als Ausgangspunkt für ein anderes zeigt, bleibt Abschnitt in dessen Notiz, solange keine Quelle es eigenständig behandelt.
- **Klassen einer Programmbibliothek:** Zusammengehörige Klassen bekommen eine gemeinsame Notiz. Eine Klasse wird nur dann eine eigene Notiz, wenn die Quelle zu ihr ein eigenes Zusammenspiel oder Regeln gibt, die man begründen muss. Zweck, Verhalten bei der Benutzung und Methoden reichen dafür nicht.
- **Vergleiche:** Liefert eine Gegenüberstellung vor allem den Inhalt der verglichenen Sachen, bleibt sie Abschnitt in deren Notiz; bei getrennten Notizen steht sie in einer und wird aus der anderen verlinkt. Eine eigene Vergleichsnotiz gibt es nur, wenn beide Seiten ohne den Vergleich eigene Notizen sind und er darüber hinaus etwas liefert.
- **Aufgaben:** Eine einzelne Übungs-, Beispiel- oder Klausuraufgabe ist keine Einheit, auch wenn sie Gegebenes und Gesuchtes nennt. `problem` meint eine im Fach benannte allgemeine Aufgabenstellung, zu der es eigene Lösungsansätze gibt.

### Stufe 2: Gegenstücke
**Gegenstücke** sind die wenigen Seiten **einer** Unterscheidung, die die Quelle selbst nebeneinanderstellt und **jede für sich definiert**. Offene Aufzählungen, Beispiele, Bestandteile einer Sache, Schritte eines Ablaufs und zusammengehörige Leitsätze sind keine Gegenstücke.

Verdient eines von ihnen nach Stufe 3 eine eigene Notiz, bekommt auch jedes andere eine, dessen Kern aus der Quelle füllbar ist, selbst wenn ihm eigener Gehalt fehlt. Es wird dann als **dünn** gemeldet. Verdient keines eine, bleiben alle zusammen.

### Stufe 3: Drei Bedingungen
Eine Einheit bekommt eine eigene Notiz, wenn alle drei gelten:
- Ihr **Kern** ist füllbar (Abschnitt 5).
- Sie hat **eigenen Gehalt**.
- Sie ist **für sich verständlich:** Man versteht sie, ohne die Einheit zu lesen, zu der sie gehört. Dass sie deren Begriffe verlinkt, ist erlaubt.

Das gilt auch für **gleichrangige Einträge**, etwa verschiedene Maße, Verfahren oder Arten: Wer sich in Definition und in Berechnung, Bedeutung, Verhalten oder Verwendung von den anderen unterscheidet und die drei Bedingungen erfüllt, bekommt eine eigene Notiz. Zusammen bleiben Einträge, die nur zusammen Sinn ergeben, nur benannt werden oder keinen eigenen Gehalt haben. Wo die Liste steht, bleiben von einem ausgegliederten Eintrag eine Zeile und der Link.

### Stufe 4: Sonst ein Abschnitt
**Im Zweifel bleibt es ein Abschnitt.** Daraus kann später eine eigene Notiz werden. Dass andere Notizen darauf verweisen wollen, erzwingt keine: Man kann auf Abschnitte verlinken.

- Der Abschnitt kommt zu der Einheit, ohne die man ihn nicht versteht. Kommen mehrere in Frage, zu der Notiz, um deren Frage es an dieser Quellenstelle geht; die anderen verlinken.
- Gibt es keine solche Einheit, kommt er in die inhaltlich nächste Notiz.
- Gibt es auch die nicht und muss der Stoff festgehalten werden, entsteht eine Notiz in der nächstliegenden Form. Sie wird als **dünn** gemeldet.

Dünne Notizen werden auch im LOG festgehalten (→ `ops-log-format.md`). Ein Abschnitt wird mit `[[Notiz#Abschnitt|Anzeigetext]]` verlinkt. Trägt er eine benannte Einheit, kommt ihr Name in `aliases` der Notiz (was dort stehen darf: `notiz-namen.md`).

### Für alle Stufen
- Eine Notiz hat genau **eine Hauptform**, die ihrer tragenden Einheit. Ein kleiner Abschnitt darf anderer Art sein.
- Eine Haupteinheit je Quellenstelle muss nicht bestimmt werden. Jede Einheit wird für sich eingeordnet.
- **Abgesetzter Stoff** (etwa grau gedruckter Text) wird wie anderer Quellenstoff behandelt. Die Notiz vermerkt, dass die Quelle ihn absetzt. Erklärt die Quelle, was die Absetzung bedeutet, gilt diese Erklärung.

## 1b. Was nicht ins Wiki gehört
- **Übungsblatt- und Klausuraufgaben mit Lösung** gehören nicht ins Wiki (→ `notiz-links.md`). Beispiele gehören dagegen in jede Notiz, auch durchgerechnet (→ Schreibregeln, Beispiele).
- **Bildschirmfotos** bleiben draußen.
- Eine **Prozedurnotiz** gibt es nur, wenn die Quelle das Vorgehen trägt. Nennt sie nur die Aufgabe, steht diese bei der Notiz des Gegenstands.

## 6. Formwechsel
Die Einordnung gilt für den heutigen Wissensstand. Gibt eine spätere Quelle mehr her (Eigenschaften, Sätze, ein Vorgehen), werden Form und Schnitt neu geprüft, auch wenn das Neue in eigenen Notizen steht. Passen danach zwei Formen, gilt die Reihenfolge aus Abschnitt 1. Beim Wechsel wird die Notiz auf das Gerüst der neuen Form umgebaut; Dateiname und Links bleiben.

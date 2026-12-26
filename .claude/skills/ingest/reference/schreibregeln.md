# Schreibregeln

Wähle Erklärungen und Beispiele so, dass der Leser den entscheidenden Zusammenhang in eigenen Worten wiedergeben kann. Was in welcher Notiz steht und wie sie heißt, regeln `klassifikation-*.md` (Zuschnitt, Form), `formen.md`, `.claude/rules/notiz-*.md` und `templates.md`. Mechanisches prüft `ops/check.py`, den Rest die Prüffragen und die Checkliste unten.

**Erklärungen vergleichen.** Was kann der Leser mit dem neuen Zugang besser nachvollziehen? Ersetze eine Erklärung nur, wenn die neue denselben Zweck besser erfüllt. Verbinde unterschiedliche Perspektiven, wenn jede etwas Eigenes verständlich macht. Bei gleichem Erklärungswert bleibt die bisherige Fassung.

## Begriffe

Jeder Fachbegriff wird beim ersten Auftreten entweder in einem Satz erklärt oder auf die Notiz verlinkt, in der er erklärt wird (bei einer Einheit ohne eigene Notiz auf den Abschnitt, in dem sie steht, → `klassifikation-schneiden.md`, 1a). Kein unerklärter Begriff bleibt stehen. Das ist die wichtigste Regel: Sie hält die Notizen für einen Leser ohne Vorwissen lesbar.

## Herkunft

- Die Quelle ist maßgeblich für die fachlichen Aussagen, Definitionen, Sätze, Formeln, Notationen und Konventionen des behandelten Wissens. Das gilt auch für Zahlenangaben. Weicht das Fachwissen in der Konvention ab (andere Schreibweise, Variante), stehen beide Fassungen da, die der Quelle zuerst, die andere erkennbar als weitere Fassung („Üblich ist auch …“).
- Darüber hinaus darf aus eigenem Wissen geschrieben werden, was dem Verstehen dient: Motivation, das Problem hinter einem Begriff, Intuition und Deutung, Einordnung, Beispiele, fehlende Zwischenschritte in Herleitungen und Beweisen, Zusammenhänge zwischen Notizen. Das ist ausdrücklich erwünscht, wenn die Quelle den Leser sonst allein lässt. Es muss nachvollziehbar bleiben (ein Beweisschritt, den der Leser selbst prüfen kann; kein Fakt, der nur auf Treu und Glauben steht).
- Definitionen, Sätze und Aussagen der Quelle stehen wortgetreu und werden nie vereinfacht. Die Vereinfachung steht daneben, in der Einleitung oder in „In einfachen Worten“.
- **Ergänzungen werden nicht gekennzeichnet:** kein `[Ergänzung]`, weder im Text noch in Überschriften. Der Leser sieht den Unterschied also nicht. Deshalb muss jede Ergänzung richtig sein, darf der Quelle nicht widersprechen und darf nicht als Aussage der Quelle ausgegeben werden.
- **Keine Stellenangaben und kein Erzählen über die Quelle:** keine Folien-, Seiten- oder Kapitelangaben, auch nicht bei Definitionen. Keine Sätze wie „Die Folie zeigt …“, „Die Vorlesung nennt …“, „im Wortlaut der Folie“, „Nachbau aus der Vorlesung“ oder „Dazu sagt die Quelle nichts“. Die Notiz erklärt die Sache; woher sie stammt, steht in `quelle`. Wissen bleibt dagegen stehen: Urheber („Conway's Law stammt von Melvin E. Conway“) und Nummern, unter denen man einen Satz oder eine Definition im Fach kennt („Satz 7.3“).

**Zwei Ausnahmen**, in denen der Text die Quelle nennt, auch hier ohne Folie oder Seite:

| Fall | So steht es da |
|---|---|
| Die Quelle ist falsch oder widerspricht sich | ein kurzer Hinweis an der betroffenen Stelle: `**Fehler in der Quelle:** Die Quelle sagt …. Richtig ist …`, mit knapper Begründung. Hat die Notiz mehrere Quellen, nennt er die betroffene beim Kurznamen (z. B. „DSA 07“). |
| Zwei Quellen definieren denselben Begriff verschieden | eigene Überschrift je Fassung `## Definition (raw/<datei>)` (so ordnet `ops/check.py` den Wortlaut zu) |

**Bestand:** Ältere Notizen tragen noch `[Ergänzung]` und Stellenangaben. Das ist kein Befund, und sie werden nicht eigens bereinigt. Schreibst du eine Notiz neu (`fix`, Migration, Mitmigrieren, Umbau auf ein anderes Gerüst), entfällt beides; aus einem markierten Quellenfehler wird der Hinweis nach der ersten Ausnahme. Ergänzt du eine Notiz nur, schreibst du das Neue ohne beides und lässt das Übrige stehen.

## Beispiele

**Zu jeder guten Notiz gehört ein Beispiel.** Es zeigt, wie die Anwendung aussieht. Das gilt für Fakten, Konzepte und Prozeduren, auch für Sätze. Welche Formen ausgenommen sind, regelt `templates.md`.

Ein Beispiel hat echte Werte: nicht „eine Relation R mit Attributen A, B, C“, sondern eine Tabelle mit Bestellnummern und Kundennamen. Rechenbeispiele zeigen jeden Zwischenschritt und das Ergebnis. Durchgerechnete Beispiele sind ausdrücklich erwünscht.

| Notiz | Das Beispiel zeigt |
|---|---|
| Prozedur | das Verfahren an einem Fall von der Eingabe bis zum Ergebnis, vollständig durchgespielt: Rechnung, Durchlauf mit Werten oder Anwendung, jeder Schritt sichtbar |
| `satz` | die Anwendung des Satzes: prüfen, ob die Voraussetzung erfüllt ist, dann die Folgerung ziehen |
| `problem` | eine konkrete Instanz der Aufgabe: was gegeben ist, was gesucht ist und wie eine Lösung aussieht |
| Fakt und übrige Konzepte | den Begriff oder Gegenstand an einem konkreten Fall, wo gerechnet wird durchgerechnet |

- **Ein Beispiel je Anwendung.** Vergleiche die Beispiele der Quelle mit einem eventuell vorhandenen Beispiel. Behalte für dieselbe Anwendung nur das Beispiel, das das Vorgehen am klarsten zeigt. Hat das, was die Notiz erklärt, mehrere verschiedene Anwendungen, bekommt jede ihr eigenes (Potenzreihen: eine Funktion entwickeln und einen Grenzwert berechnen sind zwei Anwendungen). Andere Zahlen oder eine andere Funktion bei gleichem Vorgehen sind keine neue Anwendung. Ein Gegenbeispiel steht unter Grenzen und ersetzt das Beispiel nicht.
- Beispiele aus der Quelle und selbst gebaute sind beide erlaubt. Ein selbst gebautes rechnest du nach.
- **Aufgaben aus Übungsblättern und Klausuren** kommen nicht mit Lösung ins Wiki (→ `notiz-links.md`, Was nicht in eine Notiz gehört). Hat die Quelle nur solche, baust du ein eigenes Beispiel mit anderen Werten. Beispiele, die Vorlesung oder Skript zur Erklärung vorrechnen, darfst du übernehmen.
- Code und Ausgaben gehören zum Beispiel, wo sie die Benutzung, den Aufbau oder einen Durchlauf zeigen. Halte den Ausschnitt kurz; Bildschirmfotos bleiben draußen. Beim `muster` steht der Code, der den Aufbau zeigt, unter „Lösung“, die Anwendung an einem Fall unter „Beispiel“.
- **Typische Aufgabenstellungen** ist ein zusätzlicher Abschnitt bei Prozeduren und Sätzen, wo es etwas zu sagen gibt: bei welcher Art von Aufgabe man das Verfahren oder den Satz braucht, also was typischerweise gegeben und was gesucht ist. Er ersetzt das Beispiel nicht und ist kein Pflichtteil. Rechnet die Quelle Beispiele vor oder stellt sie Aufgaben, leitest du daraus den Anwendungsfall ab, statt die Aufgabenstellung abzuschreiben. Anwendungsfälle aus eigenem Wissen sind erlaubt.
- Eine einzelne Übungs-, Beispiel- oder Klausuraufgabe macht keine eigene Notiz. Nur eine im Fach benannte allgemeine Aufgabenstellung mit eigenen Lösungsansätzen kann eine Notiz der Form `problem` werden (→ `klassifikation-typ-und-form.md`, 7). Eine Prozedurnotiz gibt es nur, wenn die Quelle das Vorgehen trägt; nennt sie nur die Aufgabe, steht diese bei der Notiz des Gegenstands, den sie abfragt.

## Lesbarkeit

**Maßstab:** Man nimmt Wissen in Häppchen auf. Ein Leser, der das Thema nicht kennt, kann an jeder Stelle einsteigen, versteht den Abschnitt für sich und verliert nie den Faden. Die Länge einer Notiz zählt nicht, die Übersicht zählt. Eine lange Notiz ist in Ordnung, solange man nicht von ihr erschlagen wird.

Die Häppchen gibt das Gerüst der Form vor (`templates.md`). Wie ein Abschnitt innen aufgebaut ist, entscheidest du nach seinem Inhalt. Es gibt keine festen Zahlen für Absätze, Sätze oder Punkte. Maßgeblich ist, was dem Leser hilft:

- **Erklärung** steht in ganzen, vollständigen Sätzen, mit dem „weil“ und „deshalb“. Stichpunkte erklären nichts. Wer erklärt, schreibt Sätze und gliedert sie so, dass man sie in Etappen aufnimmt.
- **Abschnitte sind der Normalfall, Listen die Ausnahme.** Eine Liste ist nur dann richtig, wenn alle Punkte gleichartig sind, jeder höchstens einen kurzen Satz trägt und es nicht mehr als etwa sieben sind. Sobald ein Punkt eine Formel auf eigener Zeile, eine Begründung oder einen zweiten Satz braucht, wird er ein Unterabschnitt mit eigener Überschrift (`###`) und einem Absatz. Das gilt besonders für Eigenschaften: Jede Eigenschaft, die man erklären muss, bekommt ihren Abschnitt, damit man sie findet und für sich liest. Eine lange Liste ist eine Wand aus Punkten, auch wenn jeder Punkt kurz ist. Nummerierte Listen gibt es nur für Schritte, deren Reihenfolge zählt.
- **Fälle und Vergleiche** stehen in einer Tabelle, **Schritte** in einer nummerierten Liste. Fälle mit gleichem Aufbau gehören in eine Tabelle, auch wenn die Zellen Sätze sind. Dann sind es kurze Sätze, denn lange Sätze in Zellen lesen sich schlechter als ein Absatz.
- **Rechnungen und längere Formeln** stehen auf eigenen Zeilen, Schritt für Schritt, nicht in einem Satz aneinandergereiht. Einzelne Größen im Satz sind in Ordnung. Das gilt auch in Listenpunkten: Die Formel steht unter dem Punkt auf einer eigenen Zeile, sichtbar vom Text getrennt.
- **Definitionen mit mehreren Fällen** (a), (b), (c) stehen wortgetreu, aber Fall für Fall untereinander und nicht in einem Block.
- **Wichtiges** (Definition, Merksatz, Klausurfalle) ist hervorgehoben, aber sparsam. Nicht jeder Listenpunkt bekommt einen fetten Einstieg.
- **Themen-Notizen** gliederst du frei nach dem Gegenstand. Wähle Überschriften, unter denen sich die Zusammenhänge auch beim Nachschlagen finden lassen.
- **Überschriften** folgen `templates.md` und dem jeweiligen Gerüst. Titel und Hauptabschnitte beginnen mit `##`, Unterabschnitte mit `###`. Gib ihnen sachliche Namen wie „Geltungsbereich“ oder „Rechenweg“. Vermeide Fragen und fett gesetzte Abschnittslabels.

**Prüffragen vor dem Abschluss:**
- Erkenne ich beim Überfliegen an Überschrift und erstem Satz, worum es in dem Abschnitt geht?
- Trägt ein Absatz oder ein Listenpunkt mehr als einen Gedanken, oder muss ich beim Lesen zurückspringen?
- Fehlt bei einem Punkt das „weil“, sodass man nachfragen müsste?
- Steht eine Rechnung im Satz, die man nur auf einer eigenen Zeile nachvollziehen kann?

## Zusammenhänge und Links

Ein Zusammenhang besteht aus einem **Satz mit Begründung**, nicht aus einem Link. Der Satz trägt das Wissen, der Link stützt ihn.

- Falsch: „Siehe [[Grenzwert]].“ oder „Gehört zu [[Analysis]].“
- Auch nicht gut: „Stetig in $a$ heißt: Der Grenzwert bei $a$ existiert und ist gleich $f(a)$ ([[Grenzwert]]).“ Der Link hängt als Anhang in Klammern hinter dem Satz.
- Richtig: „Stetig in $a$ heißt: Der [[Grenzwert]] bei $a$ existiert und ist gleich $f(a)$.“ Der Link sitzt auf dem Wort, um das es geht.

Der Link steht im Satz auf dem Wort selbst, nicht als Klammer oder Anhang dahinter. Dafür gibt es den Anzeigetext: `[[Notizname|Anzeigetext]]`. Vor dem Strich steht der Name der Notiz (oder ein Alias), danach der Text, wie er im Satz klingt, mit Beugung, Artikel und Satzstellung (`[[Funktionale Abhängigkeit|funktionalen Abhängigkeiten]]`). So lässt sich jeder Satz natürlich formulieren, und der Link sitzt immer auf einer Wortgruppe. Die Klammer-Form hinter dem Satz gibt es deshalb nicht. `aliases` helfen bei der Formulierung nicht: Sie sind für Suche und Dubletten-Prüfung da und nennen andere Namen derselben Sache (Abkürzung, englischer Begriff, Synonym) sowie Einheiten ohne eigene Notiz, die in dieser Notiz erklärt werden (→ `.claude/rules/notiz-namen.md`). In Tabellen wird der Strich mit Backslash geschrieben (`[[Notiz\|Text]]`), sonst hält Obsidian ihn für eine Spaltentrennung. Der Zusammenhang steht dort, wo er etwas erklärt. Die Gegenrichtung zeigen die Rückverweise in Obsidian. Steht dasselbe an zwei Stellen, wird eingebettet (`![[Notiz#Abschnitt]]`). Wo Zusammenhänge in einer Notiz stehen, regelt `templates.md`.

## Prozeduren und ihre Sätze

Eine Prozedur holt keine Sätze, Definitionen oder Eigenschaften herein, die eine eigene Notiz haben. Sie nennt sie unter „Benötigt“ mit Link und übernimmt nur, was das Verfahren anwendet: die Bedingung, unter der es gilt, oder die Aussage in einem Satz. Voraussetzung, Beweis und weitere Eigenschaften bleiben in der Notiz des Satzes.

Was als Satz eine eigene Notiz (`satz`) wird, regelt die Satzregel in `klassifikation-schneiden.md` (1a, Stufe 1), auch wenn die Quelle den Satz nur im Zusammenhang mit dem Verfahren bringt. Aussagen über Laufzeit oder Korrektheit genau dieses Verfahrens bleiben samt Beweis ein Abschnitt in seiner Notiz.

## Formeln

Jede Formel steht in LaTeX, damit Obsidian sie rendert: im Fließtext, in Tabellen und in Aufzählungen mit einfachen Dollarzeichen (`$T(n) = a \cdot T(n/b) + f(n)$`), freistehende oder lange Formeln mit doppelten (`$$ … $$`) in eigenen Zeilen. Das gilt auch für kurze Ausdrücke und einzelne Variablen, sobald sie mathematisch gemeint sind: `$a$`, `$n = b^k$`, `$\Theta(n \log n)$`, `$\log_b a$`, `$a < b$`. Nie Unicode-Mathe oder Klartext-Formeln wie `n^(log_b a)`, `Θ(n)` oder `a·T(n/b)`. Ausnahmen: Code und Pseudocode in Codeblöcken, Dateinamen und Frontmatter. Ein Dollarzeichen im Text, das kein Formelzeichen ist (Preise), wird mit `\$` geschrieben.

## Diagramme

**Für alle Notizformen.** Was erkennt der Leser in der Darstellung leichter als im Text? Wenn du das konkret beantworten kannst, darfst du auch selbst eine fachlich begründete Visualisierung entwickeln. Sonst lass sie weg. Bewahre den Erklärungsgehalt tragender Abbildungen der Quelle. Wähle dafür die verständlichste Form, auch eine Tabelle oder eine kurze Erklärung. Es gibt weder eine Mindestzahl noch einen festen Platz.

Setze die Darstellung direkt zum erklärten Gedanken. Sage im Text, worauf es ankommt und was daraus folgt. Halte Beschriftungen lesbar, erkläre die Bedeutung der Pfeile und vermittle Unterschiede auch ohne Farbe. Unterscheide schematische Beispiele von berechneten Ergebnissen.

**Mermaid** eignet sich für Abläufe, Entscheidungen, Hierarchien und fachliche Beziehungen. Wähle eine überschaubare Darstellung. Führt ein Knoten sinnvoll zu einer vorhandenen Notiz, mache ihn in Obsidian mit `internal-link` anklickbar. Verwende einfache IDs und den exakten Notiznamen als sichtbaren Text in Anführungszeichen. Markiere nur passende Knoten. Im Beispiel bleibt der erklärende Schritt C ohne Link.

```mermaid
flowchart TD
    A["Standardisierung"] -->|verändert die Gewichtung der Merkmale| B["Euklidische Distanz"]
    B --> C["Abstände zu den Mittelpunkten vergleichen"]
    C -->|bestimmt die Zuordnung bei| D["K-Means"]
    class A,B,D internal-link
```

Prüfe die Ziele anhand der vorhandenen Dateinamen, auch nach Umbenennungen. Die erklärenden Sätze behalten ihre normalen Wikilinks. `ops/check.py` überspringt Codeblöcke und prüft weder Mermaid-Syntax noch Klickziele.

**Berechnete Grafiken** eignen sich, wenn Koordinaten, Maßstab oder Zahlenwerte entscheidend sind, etwa bei Punktwolken, Funktionsgraphen oder Dendrogrammen. Erzeuge sie aus den zugrunde gelegten Daten oder Formeln als eigenständige SVG, etwa mit Python und Matplotlib. Prüfe Werte, Achsen, Einheiten und Lesbarkeit. Speichere sie bei Bedarf unter `notes/grafiken/<Notizname> - <Motiv>.svg` und bette sie direkt ein, etwa `![[notes/grafiken/Clusteranalyse - Punktwolke.svg]]`.

## Was schiefgeht

1. **Paraphrase statt Erklärung:** die Folie in anderen Worten, die Komplexität bleibt.
2. **Falsche Ergänzung:** eine Aussage aus eigenem Wissen, die nicht stimmt, der Quelle widerspricht oder ihr zugeschrieben wird. Weil Ergänzungen nicht gekennzeichnet sind, lernt der Leser den Fehler mit.
3. **Die Wand:** ein langer Absatz, der mehrere Gedanken, Fälle oder Rechenschritte trägt und erschlägt, besonders mit Formeln mittendrin. Auch eine Aufzählung, deren Punkte kleine Absätze sind, ist eine Wand.
4. **Das Skelett:** Stichpunkte, bei denen man fragen muss, wie sie gemeint sind, weil Begründung und Zusammenhang fehlen.
5. **Der nackte Link:** ein Zusammenhang, der nur aus einem Link oder einem „Gehört zu“ besteht.

## Checkliste vor dem Abschluss

- Steht ein Fachbegriff da, der weder erklärt noch verlinkt ist? → Begriffe
- Ist jede Ergänzung richtig, widerspruchsfrei zur Quelle und nicht der Quelle zugeschrieben? → Herkunft
- Stehen `[Ergänzung]`, Folien- oder Seitenangaben oder Sätze über die Quelle in neu geschriebenem Text? → Herkunft
- Ist eine Definition oder ein Satz der Quelle verändert statt wortgetreu? → Herkunft
- Hat ein Beispiel Platzhalter statt echter Werte? → Beispiele
- Fehlt das Beispiel, oder bricht es vor dem Ergebnis ab? → Beispiele
- Zeigen zwei Beispiele dieselbe Anwendung? → Beispiele (eines streichen)
- Steht eine Übungsblatt- oder Klausuraufgabe mit Lösung als Beispiel? → Beispiele (gehört nicht ins Wiki)
- Erschlägt ein Abschnitt, oder lässt er Fragen offen? → Lesbarkeit, Prüffragen
- Steht ein Zusammenhang nur als Link, oder hängt ein Link in Klammern hinter dem Satz? → Zusammenhänge und Links
- Steht eine Formel, Variable oder Laufzeit ohne `$ … $` oder `$$ … $$`? → Formeln
- Bleibt die Aussage tragender Abbildungen erhalten? Hilft jede Visualisierung beim Verstehen, stimmen Darstellung und Linkziele? → Diagramme
- Ist die Notiz verständlicher als die Quelle? → wenn nein: neu schreiben

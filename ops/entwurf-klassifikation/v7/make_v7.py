import sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()

def sub(a, b):
    global t
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, b)

def line(start):
    hits = [l for l in t.split("\n") if l.startswith(start)]
    assert len(hits) == 1, start
    return hits[0]

sub("# Entwurf v6: Wissen einordnen", "# Entwurf v7: Wissen einordnen")
sub(line("Stand: "), "Stand: v5 wurde in zwei Runden selbst getestet, v6 zusätzlich mit einem teilweise blinden Agenten. Die Änderungen von v7 sind **nicht neu getestet** und noch nicht Teil der Wiki-Regeln.")

# Ablauf: Schnitt/Form gemeinsam, Tie-Breaker immer
sub("1. **Schneiden** (Abschnitt 1a). Alle Fragen gelten je Einheit.",
    "1. **Schneiden** (Abschnitt 1a). Alle Fragen gelten je Einheit. Für „Kern füllbar“ wird zunächst die naheliegende Form angesetzt. Ändert sie sich in Schritt 2 oder 3, wird der Schnitt erneut geprüft.")
sub("Passen zwei Formen, werden auch die Trennfragen über Gruppen und Typen hinweg geprüft (Abschnitt 4).",
    "**Passen zwei Formen:** Zuerst werden die Trennfragen geprüft, auch die über Gruppen und Typen hinweg (Abschnitt 4). Bleibt es offen, gilt die Form, deren Kern den größeren Teil des Quellenstoffs zu dieser Einheit trägt. Die Nachbarform wird in der Rückmeldung genannt.")

# 1a: Sätze und Laufzeit vor den Abschnitts-Absatz
satz_alt = line("- **Sätze:** ") + "\n"
sub(satz_alt, "")
sub("Sonst wird sie ein **Abschnitt** der Einheit, ohne die man sie nicht versteht.\n",
    """**Zwei Sonderregeln** gehen den drei Bedingungen vor. Die erste gilt vor der zweiten:
1. **Laufzeit und Korrektheit:** Aussagen über Laufzeit oder Korrektheit **genau eines Verfahrens** bleiben samt Beweis und Folgerungen ein Abschnitt zu diesem Verfahren, auch wenn die Quelle sie als Satz nummeriert. Gilt eine Aussage darüber hinaus, etwa für eine ganze Klasse von Verfahren (untere Schranke), greift Regel 2.
2. **Sätze:** Stellt die Quelle sonst eine Aussage als Satz mit eigener Voraussetzung und Aussage hin, wird sie eine eigene `satz`-Notiz, auch wenn sie nur eine Sache betrifft. Das gilt für mathematische Sätze und für Sätze über Datenstrukturen.

Sonst wird eine Einheit ein **Abschnitt** der Einheit, ohne die man sie nicht versteht.
- **Zielnotiz unklar:** Kommen mehrere in Frage, bekommt den Abschnitt die Notiz, um deren Frage es an dieser Quellenstelle geht. Die anderen verlinken. Gibt es noch keine passende, gilt Punkt 3 unter „Kern nur teilweise füllbar“ (Abschnitt 5). Beides wird in der Rückmeldung genannt.
""")

sub(line("- **Listen:** "),
    """- **Listen:** Gleichartige Einträge bleiben zusammen. Ein Eintrag wird nur dann eine eigene Notiz, wenn die Quelle ihn **einzeln ausarbeitet** und er die drei Bedingungen erfüllt. Ausgearbeitet ist er durch eine eigene Begründung, einen eigenen Beweis, ein eigenes Vorgehen, eigene Eigenschaften mit Folgen oder einen eigenen erklärten Aufbau. Ein Bild oder ein bis zwei Sätze genügen nicht, auch nicht zusammen mit Beispielen. In der Liste bleiben dann eine Zeile und der Link. Das gilt auch für Zweiteilungen.
- **Klassen einer Programmbibliothek:** Für sie gilt statt der Listenregel: Zusammengehörige Klassen bekommen eine gemeinsame Notiz. Eine Klasse wird nur dann eine eigene Notiz, wenn die Quelle deutlich mehr gibt als Zweck, Verhalten bei der Benutzung und ein paar Methoden, etwa ein Zusammenspiel oder Regeln, die man begründen muss, und die drei Bedingungen erfüllt sind.""")

# 1b: Beispielcode ausserhalb von Prozeduren und Saetzen
sub("- **Typische Aufgabenstellungen** (kein Pflichtteil):",
    "- **Beispielcode** bei werkzeug, mechanismus, modell und muster: Ein kurzer Ausschnitt, der Benutzung oder Aufbau zeigt, darf bleiben. Werte eines Durchlaufs, Ausgaben und Bildschirmfotos bleiben draußen.\n- **Typische Aufgabenstellungen** (kein Pflichtteil):")

# muster
sub("- Gibt es zu einem benannten wiederkehrenden Problem eine konkrete Lösung: muster.",
    "- Gibt es zu einem in der Quelle erkennbaren wiederkehrenden Problem eine konkrete Lösung: muster.")
sub("oder gibt es eine konkrete Lösung für ein benanntes wiederkehrendes Problem? |",
    "oder gibt es eine konkrete Lösung für ein in der Quelle erkennbares wiederkehrendes Problem? |")
sub("| muster | wiederkehrendes Problem und Lösungsidee | |",
    "| muster | wiederkehrendes Problem und Lösungsidee. Die Quelle sagt, in welcher wiederkehrenden Lage man die Lösung wofür einsetzt; das Problem braucht keinen Namen. | |")

# neue Trennfragen
sub("| mechanismus / methode |",
    """| werkzeug / mechanismus | Liegt das Wissen darin, was es bietet und wie man es benutzt, oder darin, wie Teile beim Ablauf zusammenwirken? |
| werkzeug / anleitung | Beschreibt die Quelle das Hilfsmittel, oder führt sie durch Handgriffe zu einem Ergebnis? |
| werkzeug / begriff | Zeigt die Quelle, wie man selbst damit arbeitet (Befehle, Funktionen, Klassen), oder beschreibt sie nur, was es ist? |
| muster / modell | Wird eine wiederverwendbare Lösung für eine wiederkehrende Lage gegeben, oder nur abgebildet, aus welchen Elementen und Beziehungen etwas besteht? |
| mechanismus / methode |""")

sub("Die Regel gilt nicht für Abläufe, die genug zum Handeln geben,",
    "Geht es um ein Hilfsmittel, wird vorher die Trennfrage werkzeug / begriff (Abschnitt 4) gestellt.\n\nDie Regel gilt nicht für Abläufe, die genug zum Handeln geben,")

# Formwechsel verweist auf die allgemeine Regel
sub(line("Passen nach der Neuprüfung zwei Formen"),
    "Passen nach der Neuprüfung zwei Formen, gilt die Regel aus Abschnitt 1.")

# 9 und 10
sub("- Regel zur neuen Form beim Formwechsel: Beim eigenen Testfall Regression entscheidet sie nicht klar zwischen modell und objekt.\n",
    """- Regel für zwei passende Formen: „Größerer Teil des Quellenstoffs“ bleibt Ermessen. Beim Testfall Regression entscheidet sie nicht klar zwischen modell und objekt.
- Neu in v7 und ungetestet: beide Sonderregeln in 1a, die weitere Listenregel (schneidet sie zu klein?), die Regel für Programmbibliotheken, die vier neuen Trennfragen, Zielnotiz, Beispielcode.
- Programmbibliotheken: „deutlich mehr“ bleibt Ermessen.
""")

sub("| Laufzeit von Heapsort (Satz 7.3) | eigene satz-Notiz | ja |",
    "| Laufzeit von Heapsort (Satz 7.3) | **Abschnitt** in Heapsort (in v6 eigene satz-Notiz) | ja |\n| Untere Schranke für Vergleichssortierer | eigene satz-Notiz | ja |\n| Counting-Sort, Satz 9.1 und Korollar 9.2 | Abschnitt in Counting-Sort | ja |")
sub("| R² und RMSE | getrennt oder zusammen | **nein** |",
    """| R² und RMSE | getrennt oder zusammen | **nein** |
| JFrame, JLabel, JButton | eine gemeinsame werkzeug-Notiz | eher ja; „deutlich mehr“ ist bei JFrame Ermessen |
| SwingWorker | eigene Notiz; werkzeug oder mechanismus | Schnitt eher ja, Form Ermessen |
| ERP-System | begriff | ja |
| Model–View–Controller | muster, wenn das übrige Dokument herangezogen wird (Folie 38 nennt den Zweck) | eher ja |
| Stammdaten und Bewegungsdaten | Stammdaten füllen die Listenregel, Bewegungsdaten eher nicht | **nein**; es droht ein schiefer Schnitt |
| Buchen und Belege | ein Teil, eine Notiz; mechanismus, objekt oder prinzip | **nein** |""")
sub("## 10. Gegenprobe an den strittigen Fällen (Selbstprüfung, kein Test)\n",
    "## 10. Gegenprobe an den strittigen Fällen (Selbstprüfung, kein Test)\nAn mehreren dieser Fälle wurden die Regeln nachgebessert. Dass sie dort passen, belegt nichts über neuen Stoff.\n\n")

sub("- Ein Satz allein füllt zwar einen Kern,", "- Eine Angabe aus einem einzigen Textsatz füllt zwar einen Kern,")

open(dst, "w", encoding="utf-8").write(t)

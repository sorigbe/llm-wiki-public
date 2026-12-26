import sys, glob, os, re
S = sys.argv[1]

def load(n):
    hits = glob.glob(f"{S}/test-runde*/Probe {n} - *.md")
    assert len(hits) == 1, (n, hits)
    return hits[0], open(hits[0], encoding="utf-8").read()

def sub(t, a, b):
    assert t.count(a) == 1, a[:70]
    return t.replace(a, b)

def section(t, title):
    m = re.search(r"^## " + re.escape(title) + r"\n.*?(?=^## )", t, re.M | re.S)
    assert m, title
    return m.group(0)

def save(path, t):
    name = os.path.basename(path)[:-3] + " (v8).md"
    open(f"{S}/probes-v8/{name}", "w", encoding="utf-8").write(t)

# 1: eigener Anwendungsfall kennzeichnen
p, t = load(1)
t = sub(t, "- Gesucht ist die Begründung, dass `Insert`", "- [Ergänzung] Gesucht ist die Begründung, dass `Insert`")
save(p, t)

# 2: Grenzen nur, wo eine Verwechslung naheliegt
p, t = load(2)
alt = section(t, "Grenzen und Abwägungen")
gegen = [l for l in alt.split("\n") if l.startswith("- [Ergänzung] **Gegenbeispiel:**")]
assert len(gegen) == 1
t = sub(t, alt, "## Grenzen oder Gegenbeispiel\n\n"
 "- [Ergänzung] **Nicht sortiert:** Zwischen Geschwistern gibt es keine Ordnung. Im Beispiel steht die 8 vor der 5. Das Array $[4,8,5]$ ist ein Heap, aber nicht aufsteigend sortiert. Ein min-Heap liefert deshalb nur das kleinste Element sofort, nicht das größte oder ein beliebiges gesuchtes.\n"
 + gegen[0] + "\n\n")
save(p, t)

# 3: Grenzen entfaellt, Hinweis zum Beispiel bleibt beim Beispiel
p, t = load(3)
t = sub(t, section(t, "Grenzen"), "")
t = sub(t, "Vermutlich ist die Darstellung hier unvollständig.\n",
 "Vermutlich ist die Darstellung hier unvollständig.\n\n[Ergänzung] Das Beispiel läuft auch sonst anders als der Kreislauf: Hier werden erst nach dem Auftrag Komponenten bestellt.\n")
save(p, t)

# 4: Proposition 1.5.8 ist nach v8 eine eigene Satznotiz
p, t = load(4)
t = sub(t, "Die zweite Formel heißt **Regel von Sarrus**.", "Die zweite Formel heißt **Regel von Sarrus**. Als bewiesene Aussage stehen die Formeln in der Notiz [[Determinante kleiner Matrizen]].")
t = sub(t, "- Die [[Laplace-Entwicklung]] für den Schritt auf kleinere Matrizen.", "- Die [[Determinante kleiner Matrizen]] als feste Formeln bis drei Zeilen.\n- Die [[Laplace-Entwicklung]] für den Schritt auf kleinere Matrizen.")
save(p, t)

# 5: nur das Gegenbeispiel bleibt, Aufwandshinweis zur Motivation
p, t = load(5)
alt = section(t, "Grenzen")
gegen = [l for l in alt.split("\n") if "**Gegenbeispiel ohne Vorzeichen:**" in l]
assert len(gegen) == 1
t = sub(t, alt, "## Gegenbeispiel\n\n" + gegen[0].lstrip("- ") + "\n\n")
t = sub(t, "Besonders viel spart man, wenn eine Zeile oder Spalte viele Nullen hat.",
 "Besonders viel spart man, wenn eine Zeile oder Spalte viele Nullen hat. [Ergänzung] Ohne Nullen spart die Entwicklung dagegen nichts: Wer immer weiter entwickelt, erhält wieder $n!$ Produkte wie in der Leibniz-Formel.")
save(p, t)

# 6: Grenzen entfaellt, die zwei tragenden Hinweise ziehen um
p, t = load(6)
t = sub(t, section(t, "Grenzen"), "")
t = sub(t, "Der zufällige Fehler $\\varepsilon$ ist unabhängig von $X$ und hat den Mittelwert 0.",
 "Der zufällige Fehler $\\varepsilon$ ist unabhängig von $X$ und hat den Mittelwert 0.\n\n[Ergänzung] Ist der wahre Zusammenhang stark gekrümmt, passt keine Gerade gut. Die Schätzung liefert trotzdem eine.")
t = sub(t, "- Die Unsicherheit der Koeffizienten", "- [Ergänzung] Wirken mehrere Eingangsgrößen zugleich, kann ihr Einfluss fälschlich dem einen Prädiktor zugerechnet werden. Dafür gibt es die [[Multiple lineare Regression]].\n- Die Unsicherheit der Koeffizienten")
save(p, t)

# 6, zweiter Schritt: Luecke der Folien schliessen (Berechnung der Koeffizienten)
p6 = glob.glob(f"{S}/probes-v8/Probe 6 - *.md")[0]
t = open(p6, encoding="utf-8").read()
t = sub(t, " Wie man die minimierenden Werte ausrechnet, zeigen die Folien nicht.", r"""

Wie man die Werte ausrechnet, zeigen die Folien nicht. Das ergänzt der folgende Abschnitt.

### [Ergänzung] Wie rechnet man die Schätzwerte aus?

Mit den Mittelwerten $\bar x$ und $\bar y$ aller Beobachtungen gilt:

$$\hat\beta_1 = \frac{\sum_{i=1}^{n}(x_i-\bar x)(y_i-\bar y)}{\sum_{i=1}^{n}(x_i-\bar x)^2} \qquad\qquad \hat\beta_0 = \bar y - \hat\beta_1\,\bar x$$

Man rechnet in dieser Reihenfolge: erst die beiden Mittelwerte, dann die Steigung $\hat\beta_1$, zuletzt den Achsenabschnitt $\hat\beta_0$.

**Voraussetzung:** Nicht alle $x_i$ sind gleich. Sonst ist der Nenner 0. Anschaulich: Aus Beobachtungen an nur einer Stelle lässt sich keine Steigung ablesen.

**Lesart:** Der Zähler ist positiv, wenn überdurchschnittliche $x$-Werte überwiegend zusammen mit überdurchschnittlichen $y$-Werten auftreten. Dann steigt die Gerade. Dabei zählen weit vom Mittelwert entfernte Paare stärker. Der Nenner misst, wie weit die $x$-Werte streuen. Die zweite Formel besagt, dass die Gerade durch den Punkt $(\bar x, \bar y)$ geht.

### [Ergänzung] Woher kommen die Formeln?

RSS hängt von zwei Zahlen ab, den beiden gewählten Koeffizienten:

$$\mathrm{RSS}(\hat\beta_0,\hat\beta_1) = \sum_{i=1}^{n}(y_i-\hat\beta_0-\hat\beta_1 x_i)^2$$

Im Minimum sind beide [[Partielle Ableitung|partiellen Ableitungen]] gleich 0.

1. Die Ableitung nach $\hat\beta_0$ ergibt $\sum e_i = 0$: Die Residuen heben sich in der Summe auf. Teilt man durch $n$, folgt $\hat\beta_0 = \bar y - \hat\beta_1 \bar x$.
2. Die Ableitung nach $\hat\beta_1$ ergibt $\sum x_i e_i = 0$.
3. Weil $\sum e_i = 0$ ist, gilt dann auch $\sum (x_i-\bar x)\,e_i = 0$. Nach 1 ist $e_i = (y_i-\bar y) - \hat\beta_1 (x_i-\bar x)$. Setzt man das ein und löst nach $\hat\beta_1$ auf, erhält man die Formel für die Steigung.

**Warum ist das ein Minimum?** Verschiebt man die gefundenen Werte um $d_0$ und $d_1$, wächst RSS genau um $\sum (d_0 + d_1 x_i)^2$, weil die gemischten Glieder wegen 1 und 2 wegfallen. Dieser Zuwachs ist nie negativ. Sind nicht alle $x_i$ gleich, ist er nur für $d_0 = d_1 = 0$ gleich 0. Es gibt also genau ein Minimum.""")
open(p6, "w", encoding="utf-8").write(t)

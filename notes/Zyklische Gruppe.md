---
type: konzept
form: objekt
fach: mathematik
thema: "[[Zyklische Gruppen]]"
quelle:
  - raw/Lineare-Algebra Albrecht-Beutelspacher.pdf
aliases:
  - Ordnung eines Elements
  - zyklische Untergruppe
  - Erzeugnis einer Gruppe
tags:
  - lineare-algebra
  - gruppen
erstellt: 2026-12-24
aktualisiert: 2026-12-24
---
## Zyklische Gruppe

Eine zyklische Gruppe entsteht aus einem einzigen Element. Man verknüpft es immer wieder mit sich selbst, nimmt sein Inverses hinzu und erhält so alle Elemente der Gruppe. Die ganzen Zahlen entstehen so aus der Eins, die Stunden auf einer Uhr aus einem Schritt von einer Stunde. Solche Gruppen sind die einfachsten, die es gibt.

## Motivation

In jeder Gruppe kann man ein beliebiges Element herausgreifen und seine Potenzen bilden. Was dabei entsteht, ist immer eine zyklische Untergruppe. Wer die zyklischen Gruppen kennt, versteht deshalb, wie sich jedes einzelne Element einer beliebigen Gruppe verhält.

## Definition

Seien $g_1, g_2, \dots$ Elemente einer [[Gruppe]] $G$. Das **Erzeugnis** $\langle g_1, g_2, \dots \rangle$ ist der Durchschnitt aller [[Untergruppe|Untergruppen]] von $G$, die diese Elemente enthalten. Für ein einzelnes Element $g$ ist

$$\langle g \rangle = \{g^z \mid z \in \mathbb{Z}\}$$

die von $g$ erzeugte **zyklische Untergruppe**. Eine Gruppe heißt **zyklisch**, wenn sie von einem Element erzeugt wird. In additiver Schreibweise heißt das $G = \{z g \mid z \in \mathbb{Z}\}$.

Die **Ordnung eines Elements** $g$ ist die Ordnung der von ihm erzeugten Untergruppe $\langle g \rangle$.

## Deutung

Die Potenzen sind wie Schritte gleicher Länge: $g^3$ heißt dreimal $g$, $g^0 = e$ heißt stehen bleiben, $g^{-2}$ heißt zwei Schritte zurück. Kehrt man nach einigen Schritten an den Anfang zurück, läuft man im Kreis, sonst immer weiter geradeaus.

## Eigenschaften

### Das Erzeugnis als Menge aller Produkte

Das Erzeugnis besteht genau aus allen Produkten, die man aus den $g_i$ und ihren Inversen bilden kann. Diese Produkte bilden nämlich nach dem [[Untergruppenkriterium]] eine Untergruppe, die alle $g_i$ enthält, und jede solche Untergruppe muss alle diese Produkte enthalten. Also ist sie die kleinste und damit der Durchschnitt.

### Endlich oder unendlich

Sind alle Potenzen von $g$ verschieden, ist die Ordnung unendlich. Andernfalls ist sie die kleinste positive Zahl $k$ mit $g^k = e$, was der [[Satz über die Ordnung eines Gruppenelements]] zeigt. Eine endliche zyklische Gruppe der Ordnung $m$ mit erzeugendem Element $g$ ist deshalb

$$G = \{g^0, g^1, \dots, g^{m-1}\}.$$

### Abelsch

Jede zyklische Gruppe ist abelsch, weil $g^a g^b = g^{a+b} = g^b g^a$ ist.

## Beispiel

Die Gruppe $(\mathbb{Z}, +)$ wird von $1$ erzeugt, $(\mathbb{Z}_n, +)$ ebenfalls und hat die Ordnung $n$. In $\mathbb{Z}_5 \setminus \{0\}$ mit der Multiplikation erzeugt $2$ alles:

$$2^1 = 2, \quad 2^2 = 4, \quad 2^3 = 3, \quad 2^4 = 1.$$

Die Ordnung von $2$ ist also $4$. Die Ordnung von $4$ ist dagegen $2$, weil schon $4^2 = 1$ ist.

## Grenzen

Nicht jede Gruppe ist zyklisch. In der [[Prime Restklassengruppe|primen Restklassengruppe]] modulo $12$ hat jedes Element außer $1$ die Ordnung $2$, kein einzelnes erzeugt alle vier. Auch die [[Volle lineare Gruppe|volle lineare Gruppe]] ist für größere Matrizen nicht zyklisch, sie ist nicht einmal abelsch.

## Zusammenhänge

- Bis auf die Namen der Elemente gibt es nur sehr wenige zyklische Gruppen, wie die [[Klassifikation der zyklischen Gruppen]] zeigt.
- Das Erzeugnis entspricht dem [[Unterraum|Span]] in Vektorräumen: Beide sind die kleinste Unterstruktur, die gegebene Elemente enthält.

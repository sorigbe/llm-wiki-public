---
type: konzept
form: satz
fach: mathematik
thema: "[[Zyklische Gruppen]]"
quelle:
  - raw/Lineare-Algebra Albrecht-Beutelspacher.pdf
aliases: []
tags:
  - lineare-algebra
  - gruppen
erstellt: 2026-12-24
aktualisiert: 2026-12-24
---
## Satz über die Untergruppen einer zyklischen Gruppe

Bei einer zyklischen Gruppe gibt es zu jedem Teiler ihrer Größe auch wirklich eine Untergruppe dieser Größe. Man findet sie, indem man in größeren Schritten durch die Gruppe läuft. Für allgemeine Gruppen ist das nicht selbstverständlich.

## Motivation

Der Satz von Lagrange sagt nur, welche Größen nicht vorkommen. Bei zyklischen Gruppen weiß man mit diesem Satz genau, welche vorkommen, und kann die Untergruppen hinschreiben.

## Voraussetzung

Sei $G$ eine [[Zyklische Gruppe|zyklische Gruppe]] der Ordnung $n$, erzeugt von $g$, und $k$ ein Teiler von $n$.

## Aussage

Dann hat $G$ eine [[Untergruppe]] der Ordnung $k$.

## Beweisidee

Man sucht ein Element, das nach genau $k$ Schritten wieder bei $e$ ankommt.

## Beweis

Sei $n = k m$ und $h = g^m$. Dann ist $h^k = g^{k m} = g^n = e$. Für $0 < j < k$ ist $h^j = g^{m j}$ mit $0 < m j < n$, also nicht $e$, weil $g$ die Ordnung $n$ hat. Nach dem [[Satz über die Ordnung eines Gruppenelements]] hat $h$ die Ordnung $k$, und $\langle h \rangle$ ist die gesuchte Untergruppe.

## Beispiel

In $(\mathbb{Z}_{12}, +)$ mit erzeugendem Element $1$ gibt es zum Teiler $4$ die Untergruppe aus den Vielfachen von $3$, also $\{0, 3, 6, 9\}$. Zum Teiler $6$ gehört $\{0, 2, 4, 6, 8, 10\}$.

## Typische Aufgabenstellungen

- Alle Untergruppen einer zyklischen Gruppe angeben.

## Grenzen

Ohne die Voraussetzung zyklisch gilt das nicht allgemein, etwa hat die alternierende Gruppe $A_4$ keine Untergruppe mit sechs Elementen.

## Zusammenhänge

- Der Satz ist die Umkehrung zum [[Satz von Lagrange]] für diesen Fall.

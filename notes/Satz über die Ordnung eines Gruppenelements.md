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
## Satz über die Ordnung eines Gruppenelements

Verknüpft man ein Element immer wieder mit sich selbst, kommt man entweder nie zum neutralen Element zurück oder irgendwann zum ersten Mal. Die Zahl der Schritte bis dahin ist genau die Anzahl der verschiedenen Elemente, die dabei entstehen. Man muss die erzeugte Untergruppe also nicht aufschreiben, um ihre Größe zu kennen.

## Motivation

Die Ordnung eines Elements ist als Größe einer Untergruppe definiert. Der Satz macht daraus eine Rechnung, die man Schritt für Schritt ausführen kann.

## Voraussetzung

Sei $g$ ein Element einer [[Gruppe]] $G$.

## Aussage

Die [[Zyklische Gruppe|Ordnung]] von $g$ ist entweder unendlich oder die kleinste positive ganze Zahl $k$ mit $g^k = e$.

## Beweisidee

Ist die erzeugte Untergruppe endlich, müssen sich Potenzen wiederholen. Aus einer Wiederholung gewinnt man einen Exponenten, der zu $e$ führt.

## Beweis

Ist $\langle g \rangle$ unendlich, ist nichts zu zeigen. Sei also $\langle g \rangle$ endlich. Dann können die Potenzen $g^1, g^2, g^3, \dots$ nicht alle verschieden sein, es gibt $a < b$ mit $g^a = g^b$. Durch Kürzen folgt $g^{b-a} = e$. Es gibt also positive Exponenten mit diesem Ergebnis, und $k$ sei der kleinste.

Die Elemente $g^0, g^1, \dots, g^{k-1}$ sind verschieden, denn $g^a = g^b$ mit $0 \le a < b < k$ gäbe $g^{b-a} = e$ mit $0 < b - a < k$. Andere Elemente gibt es nicht: Schreibt man eine ganze Zahl $z$ mit [[Division mit Rest]] als $z = q k + r$ mit $0 \le r < k$, so ist $g^z = (g^k)^q g^r = g^r$. Also hat $\langle g \rangle$ genau $k$ Elemente.

Das Inverse von $g^i$ ist dabei $g^{k-i}$.

## Beispiel

In $\mathbb{Z}_7 \setminus \{0\}$ mit der Multiplikation sind die Potenzen von $2$ nacheinander $2, 4, 1$. Die kleinste Zahl mit $2^k = 1$ ist $3$, also hat $2$ die Ordnung $3$. Damit ist auch $2^{100} = 2^{99} \cdot 2 = 2$, weil $99$ ein Vielfaches von $3$ ist.

## Typische Aufgabenstellungen

- Die Ordnung eines Elements in einer endlichen Gruppe bestimmen.
- Eine hohe Potenz vereinfachen, indem man den Exponenten durch den Rest bei Division durch die Ordnung ersetzt.

## Grenzen

Ein Exponent $k$ mit $g^k = e$ muss nicht die Ordnung sein. In $\mathbb{Z}_7$ ist auch $2^6 = 1$, die Ordnung ist trotzdem $3$. Jeder solche Exponent ist aber ein Vielfaches der Ordnung.

## Zusammenhänge

- In der additiven Gruppe der ganzen Zahlen hat jedes Element außer der Null unendliche Ordnung.

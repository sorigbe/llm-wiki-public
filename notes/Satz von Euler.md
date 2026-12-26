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
  - zahlentheorie
erstellt: 2026-12-24
aktualisiert: 2026-12-24
---
## Satz von Euler

Nimmt man eine Zahl, die mit dem Modul keinen Teiler gemeinsam hat, und potenziert sie mit der Anzahl aller solchen Reste, bleibt beim Teilen durch den Modul der Rest eins. Damit wiederholen sich Potenzen auch bei zusammengesetzten Moduln in festen Abständen. Der Satz trägt den Namen von Leonhard Euler, der von 1707 bis 1783 lebte.

## Motivation

Der kleine Satz von Fermat gilt nur für Primzahlen. Der Satz von Euler überträgt ihn auf beliebige Moduln. Darauf beruhen Verschlüsselungsverfahren, die mit großen zusammengesetzten Zahlen rechnen.

## Voraussetzung

Sei $n \ge 2$ und $g \in \{1, \dots, n - 1\}$ teilerfremd zu $n$.

## Aussage

$$g^{|\mathbb{Z}_n^*|} \bmod n = 1.$$

## Beweis

Weil $g$ teilerfremd zu $n$ ist, liegt es in der [[Prime Restklassengruppe|primen Restklassengruppe]] $\mathbb{Z}_n^*$. Diese ist eine endliche Gruppe mit neutralem Element $1$. Nach dem [[Kleiner Satz von Fermat|kleinen Satz von Fermat]] ist $g^{|\mathbb{Z}_n^*|} = 1$ in dieser Gruppe.

## Beispiel

Für $n = 10$ ist $\mathbb{Z}_{10}^* = \{1, 3, 7, 9\}$ mit vier Elementen. Also ist $7^4 \bmod 10 = 1$, und tatsächlich ist $7^4 = 2401$. Die letzte Ziffer von $7^{222}$ folgt wegen $222 = 4 \cdot 55 + 2$ aus $7^2 = 49$: Sie ist $9$.

## Typische Aufgabenstellungen

- Die letzten Ziffern einer hohen Potenz bestimmen.
- Zu einer teilerfremden Zahl das Inverse modulo $n$ als Potenz angeben.

## Grenzen

Ist $g$ nicht teilerfremd zu $n$, gilt die Aussage nicht: Für $n = 10$ endet jede Potenz von $2$ auf eine gerade Ziffer, nie auf $1$.

## Zusammenhänge

- Die Anzahl der teilerfremden Reste heißt in der Zahlentheorie Eulersche Funktion und wird meist mit $\varphi(n)$ bezeichnet.

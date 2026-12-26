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
## Kleiner Satz von Fermat

Verknüpft man in einer endlichen Gruppe ein Element so oft mit sich selbst, wie die Gruppe Elemente hat, landet man beim neutralen Element. Für das Rechnen mit Resten bei Primzahlen heißt das, dass sich Potenzen in festen Abständen wiederholen. Der Satz ist nach Pierre de Fermat benannt, der von 1601 bis 1665 lebte.

## Motivation

Mit dem Satz lassen sich riesige Potenzen modulo einer Primzahl auf kleine zurückführen, ohne sie auszurechnen. Er ist außerdem ein Werkzeug, um zu prüfen, ob eine Zahl zusammengesetzt ist.

## Voraussetzung

Sei $G$ eine endliche [[Gruppe]] und $g \in G$.

## Aussage

$$g^{|G|} = e.$$

## Beweisidee

Der Exponent $|G|$ ist ein Vielfaches der Ordnung von $g$.

## Beweis

Sei $k$ die [[Zyklische Gruppe|Ordnung]] von $g$. Nach dem [[Satz von Lagrange für Gruppenelemente]] ist $|G| = k m$ für eine ganze Zahl $m$. Also ist $g^{|G|} = (g^k)^m = e^m = e$.

## Folgerungen

### Die ursprüngliche Fassung

Sei $p$ eine Primzahl und $g \in \{1, 2, \dots, p - 1\}$. Dann ist

$$g^{p-1} \bmod p = 1.$$

Denn die [[Prime Restklassengruppe|multiplikative Gruppe]] modulo $p$ hat $p - 1$ Elemente.

## Beispiel

Für $p = 7$ und $g = 3$ ist $3^6 = 729 = 7 \cdot 104 + 1$, also $3^6 \bmod 7 = 1$. Damit ist $3^{602} \bmod 7$ leicht: Wegen $602 = 6 \cdot 100 + 2$ ist es $3^2 \bmod 7 = 2$.

## Typische Aufgabenstellungen

- Den Rest einer sehr hohen Potenz modulo einer Primzahl berechnen.
- Zeigen, dass eine Zahl nicht prim ist, weil die Gleichung für eine Basis verletzt ist.

## Grenzen

Die ursprüngliche Fassung braucht eine Primzahl: $3^5 \bmod 6 = 3$, nicht $1$. Aus der Gleichung darf man auch nicht schließen, dass $p$ prim ist, denn es gibt zusammengesetzte Zahlen, die sie für viele Basen erfüllen.

## Zusammenhänge

- Für zusammengesetzte Moduln tritt der [[Satz von Euler]] an seine Stelle.

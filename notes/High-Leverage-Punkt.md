---
type: konzept
form: objekt
fach: statistik
thema: "[[Regressionsdiagnostik]]"
quelle:
  - raw/An-Introduction-to-Statistical-Learning-with-Applications-in-Python Trevor-Hastie.pdf
aliases:
  - Hebelwirkung
  - Leverage
  - Hebelpunkt
  - Leverage-Statistik
tags:
  - statistik
  - regression
erstellt: 2026-12-23
aktualisiert: 2026-12-23
---
## High-Leverage-Punkt

Ein High-Leverage-Punkt ist eine Beobachtung mit ungewöhnlichen Eingabewerten, etwa weit außerhalb des Bereichs aller anderen. Solche Punkte ziehen die Regressionsgerade stark zu sich. Nimmt man einen heraus, kann sich das Ergebnis deutlich ändern. Er ist etwas anderes als ein [[Ausreißer#Ausreißer in der Regression|Ausreißer]], bei dem die Zielgröße ungewöhnlich ist.

## Motivation

Hängt das Ergebnis einer Regression an ein oder zwei Punkten, steht und fällt die ganze Anpassung mit deren Richtigkeit. Ein Messfehler an einem solchen Punkt verfälscht alles, deshalb muss man sie finden.

## Definition

„Observations with high leverage have an unusual value for $x_i$.“

## Deutung

Der Name kommt vom Hebel: Ein Punkt weit vom Schwerpunkt der Eingaben hat einen langen Hebelarm und kann die Gerade mit wenig Aufwand kippen.

![[notes/grafiken/High-Leverage-Punkt - Vergleich.svg]]

Links verschiebt ein Punkt mit ungewöhnlichem $y$ die Gerade nur etwas nach oben. Rechts dreht ein Punkt mit ungewöhnlichem $x$ die Steigung fast ganz weg.

## Eigenschaften

### Die Leverage-Statistik

Bei einem Prädiktor misst man die Hebelwirkung mit

$$h_i = \frac{1}{n} + \frac{(x_i - \bar x)^2}{\sum_{i'=1}^{n} (x_{i'} - \bar x)^2}$$

Sie wächst mit dem Abstand von $x_i$ zum Mittelwert $\bar x$.

### Wertebereich und Durchschnitt

$h_i$ liegt zwischen $1/n$ und $1$, der Durchschnitt über alle Beobachtungen ist stets $(p+1)/n$. Ein Wert, der diesen Durchschnitt weit übersteigt, weist auf hohe Hebelwirkung hin.

### Mehrere Prädiktoren

Ein Punkt kann in jedem Prädiktor für sich unauffällig sein und doch in der **Kombination** ungewöhnlich, etwa eine Person mit durchschnittlicher Größe und durchschnittlichem Gewicht, deren Verhältnis beider Werte nirgends sonst vorkommt. Einzelne Plots je Prädiktor übersehen das.

### Die gefährliche Kombination

Ein Punkt mit hoher Hebelwirkung **und** großem studentisiertem Residuum (ein Ausreißer) wirkt besonders stark auf die Anpassung.

## Beispiel

$x = 1, 2, 3, 4, 10$, also $\bar x = 4$ und $\sum (x_i - \bar x)^2 = 9 + 4 + 1 + 0 + 36 = 50$.

| $x_i$ | $1$ | $2$ | $3$ | $4$ | $10$ |
|---|---|---|---|---|---|
| $h_i$ | $0{,}38$ | $0{,}28$ | $0{,}22$ | $0{,}20$ | $0{,}92$ |

Der Durchschnitt ist $(1+1)/5 = 0{,}4$, und der Punkt bei $10$ liegt mit $0{,}92$ weit darüber. Liegen die ersten vier Punkte auf $y = x$ und der fünfte bei $(10, 2)$, fällt die Steigung von $1$ auf $0{,}04$.

## Grenzen

Ein hoher Wert von $h_i$ heißt nicht, dass der Punkt falsch ist. Liegt er auf der Linie der übrigen Daten, stützt er die Anpassung sogar.

## Zusammenhänge

- Der [[Ausreißer#Ausreißer in der Regression|Ausreißer]] ist das Gegenstück: ungewöhnliches $y$ statt ungewöhnliches $x$.
- Aufgetragen gegen die studentisierten Residuen zeigt sich im [[Residuenplot auswerten|Residuenplot]], welche Punkte beides sind.

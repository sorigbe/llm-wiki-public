---
type: fakt
form: formel
fach: statistik
thema: "[[Regressionsdiagnostik]]"
quelle:
  - raw/An-Introduction-to-Statistical-Learning-with-Applications-in-Python Trevor-Hastie.pdf
aliases:
  - VIF
  - Variance Inflation Factor
tags:
  - statistik
  - regression
erstellt: 2026-12-23
aktualisiert: 2026-12-23
---
## Varianzinflationsfaktor

## Formel

$$\mathrm{VIF}(\hat\beta_j) = \frac{1}{1 - R^2_{X_j \mid X_{-j}}}$$

## Größen

| Größe | Bedeutung |
|---|---|
| $\mathrm{VIF}(\hat\beta_j)$ | Faktor, um den die Varianz von $\hat\beta_j$ durch die übrigen Prädiktoren aufgebläht wird |
| $R^2_{X_j \mid X_{-j}}$ | [[Bestimmtheitsmaß]] einer Regression von $X_j$ auf alle anderen Prädiktoren |

## Grundidee und Interpretation

Der VIF ist das Verhältnis der Varianz von $\hat\beta_j$ im Modell mit allen Prädiktoren zur Varianz, die $\hat\beta_j$ hätte, wenn man $X_j$ allein verwendet. Lässt sich $X_j$ fast ganz aus den anderen Prädiktoren vorhersagen, ist $R^2$ nahe $1$, der Nenner fast $0$ und der Faktor groß. Der VIF findet deshalb auch Abhängigkeiten von drei oder mehr Prädiktoren, die keine einzelne Korrelation zeigt.

## Wertebereich

Der kleinstmögliche Wert ist $1$: keine Kollinearität. Als Faustregel gilt ein Wert über $5$ oder $10$ als problematisch.

## Rechenbeispiel

| $R^2_{X_j \mid X_{-j}}$ | $0$ | $0{,}5$ | $0{,}9$ | $0{,}99$ |
|---|---|---|---|---|
| VIF | $1$ | $2$ | $10$ | $100$ |

In der Regression der Kreditkartenschuld auf Alter, Rating und Limit sind die Werte $1{,}01$, $160{,}67$ und $160{,}59$. Für Rating heißt das $R^2 = 1 - 1/160{,}67 \approx 0{,}994$: Rating ist fast ganz durch die anderen erklärt. Der Standardfehler wächst etwa mit $\sqrt{\mathrm{VIF}} \approx 12{,}7$, was zur beobachteten Verzwölffachung passt.

Die Werbebudgets für TV, Radio und Zeitung haben dagegen VIF $1{,}005$, $1{,}145$ und $1{,}145$, also keine Kollinearität.

## Verwendung

Der VIF dient dazu, [[Kollinearität]] zu erkennen. In Python berechnet ihn die Funktion `variance_inflation_factor()` aus statsmodels, wie in [[Lineare Regression in Python#Der Weg über die Modellmatrix|der Regression in Python]].

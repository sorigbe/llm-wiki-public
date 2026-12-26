---
type: prozedur
form: anleitung
fach: statistik
thema: "[[Regressionsdiagnostik]]"
quelle:
  - raw/An-Introduction-to-Statistical-Learning-with-Applications-in-Python Trevor-Hastie.pdf
aliases:
  - Residuenplot
  - Residual Plot
  - Residuendiagramm
tags:
  - statistik
  - regression
erstellt: 2026-12-23
aktualisiert: 2026-12-23
---
## Residuenplot auswerten

Am Ende steht ein Urteil darüber, ob ein angepasstes Regressionsmodell zu den Daten passt. Man trägt dazu die [[Ordinary Least Squares#Was ein Residuum ist|Residuen]], also beobachteter minus vorhergesagter Wert, gegen die vorhergesagten Werte auf. Ein erkennbares Muster weist auf ein Problem, eine strukturlose Wolke ist gut.

## Motivation

Kennzahlen wie $R^2$ fassen die Anpassung in einer Zahl zusammen und verschweigen, **wie** das Modell danebenliegt. Ein Bild der Residuen macht sichtbar, ob die Abweichungen Zufall sind oder ein System haben. Man setzt es nach jeder Anpassung ein, bevor man die Koeffizienten deutet.

## Voraussetzung

Ein angepasstes Modell mit den vorhergesagten Werten $\hat y_i$ und den Residuen $e_i = y_i - \hat y_i$.

## Vorgehen

1. Die Residuen über den vorhergesagten Werten $\hat y_i$ auftragen. Bei nur einem Prädiktor kann man auch $x_i$ nehmen.
2. Eine Nulllinie einzeichnen, bei Bedarf eine geglättete Kurve durch die Residuen, damit ein Trend sichtbar wird.
3. Das Muster nach der Tabelle einordnen.
4. Für einzelne weit entfernte Punkte die studentisierten Residuen prüfen, für Punkte mit ungewöhnlichen Eingaben die [[High-Leverage-Punkt|Hebelwirkung]].
5. Abhilfe wählen, neu anpassen und erneut auftragen.

![[notes/grafiken/Residuenplot auswerten - Muster.svg]]

| Muster | Problem | Mögliche Abhilfe |
|---|---|---|
| U-förmige Kurve | Die Beziehung ist nicht linear. | [[Variablentransformation]] des Prädiktors, etwa $\log X$, $\sqrt X$ oder $X^2$ |
| Trichter, Streuung wächst | [[Heteroskedastizität]] | Zielgröße transformieren oder gewichtet anpassen |
| Einzelner Punkt weit ab | [[Ausreißer#Ausreißer in der Regression\|Ausreißer]] | Ursache prüfen |
| Benachbarte Residuen ähnlich, gegen die Zeit aufgetragen | [[Korrelierte Fehlerterme]] | Zeitreihenverfahren, besseres Studiendesign |

## Beispiel

Die Daten $(x, y)$ seien $(1,1)$, $(2,4)$, $(3,9)$, $(4,16)$, $(5,25)$. Die angepasste Gerade ist $\hat y = -7 + 6x$.

| $x$ | $y$ | $\hat y$ | $e = y - \hat y$ |
|---|---|---|---|
| $1$ | $1$ | $-1$ | $2$ |
| $2$ | $4$ | $5$ | $-1$ |
| $3$ | $9$ | $11$ | $-2$ |
| $4$ | $16$ | $17$ | $-1$ |
| $5$ | $25$ | $23$ | $2$ |

Die Residuen sind oben, unten, oben: eine U-Form. Die Beziehung ist gekrümmt. Nimmt man $x^2$ als zweiten Prädiktor auf, sind alle Residuen $0$.

In echten Daten zeigt sich dasselbe beim Benzinverbrauch: Die Meilen pro Gallone, gegen die PS einer Reihe von Autos mit einer Geraden angepasst, ergeben Residuen in U-Form. Mit $\text{horsepower}^2$ verschwindet das Muster, und $R^2$ steigt von $0{,}606$ auf $0{,}688$.

## Typische Aufgabenstellungen

- Gegeben ist ein Residuenplot, gesucht ist das Problem und eine passende Abhilfe.

## Typische Fehler

- **Residuen gegen $y$ statt gegen $\hat y$ auftragen.** Sie hängen dann von selbst mit $y$ zusammen, und ein Muster täuscht.
- **Aus wenigen Punkten ein Muster lesen.** Zufall sieht oft nach Struktur aus.

## Benötigt

- Das [[Ordinary Least Squares|OLS-Verfahren]] liefert die Vorhersagen und damit die Residuen.
- Für die Größe eines Ausreißers braucht man studentisierte Residuen: das Residuum geteilt durch seinen geschätzten Standardfehler.

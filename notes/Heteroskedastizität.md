---
type: konzept
form: objekt
fach: statistik
thema: "[[Regressionsdiagnostik]]"
quelle:
  - raw/An-Introduction-to-Statistical-Learning-with-Applications-in-Python Trevor-Hastie.pdf
aliases:
  - Nichtkonstante Fehlervarianz
  - Homoskedastizität
  - Gewichtete kleinste Quadrate
  - Weighted Least Squares
tags:
  - statistik
  - regression
erstellt: 2026-12-23
aktualisiert: 2026-12-23
---
## Heteroskedastizität

Heteroskedastizität heißt, dass die zufälligen Fehler je nach Beobachtung verschieden stark streuen. Oft streuen sie bei großen Werten mehr als bei kleinen, und das Bild der Residuen gleicht einem Trichter. Die lineare Regression setzt das Gegenteil voraus, überall gleiche Streuung (Homoskedastizität).

## Motivation

Die Ausgaben reicher Haushalte schwanken viel stärker als die armer. Ein Modell, das mit einer einzigen Fehlerstreuung für alle rechnet, ist für die einen zu sicher und für die anderen zu unsicher. Standardfehler, Intervalle und Tests stützen sich aber auf diese eine Streuung.

## Definition

Die Annahme ist, dass alle Fehler dieselbe Varianz haben: $\mathrm{Var}(\varepsilon_i) = \sigma^2$. Sind die Varianzen dagegen nicht konstant („non-constant variances in the errors“), spricht man von Heteroskedastizität.

## Deutung

Die Streuung der Residuen ist nicht mehr ein gleich breites Band um die Nulllinie, sondern wird mit wachsendem vorhergesagten Wert breiter, eine Trichterform.

## Eigenschaften

### Folge für die Auswertung

Die [[Genauigkeit der Koeffizienten#Standardfehler|Standardfehler]], [[Konfidenzintervall|Konfidenzintervalle]] und [[Hypothesentest durchführen|Hypothesentests]] der linearen Regression beruhen auf der konstanten Varianz und sind bei Heteroskedastizität nicht mehr verlässlich.

### Zielgröße transformieren

Eine konkave Funktion wie $\log Y$ oder $\sqrt Y$ staucht große Werte stärker als kleine. Dadurch gleicht sich die Streuung an.

### Gewichtete kleinste Quadrate

Kennt man die Varianz jeder Beobachtung ungefähr, gibt man den verlässlichen Punkten mehr Gewicht. Die Gewichte sind proportional zum Kehrwert der Varianz. Ist die Antwort $i$ der Mittelwert aus $n_i$ unkorrelierten Rohwerten mit Varianz $\sigma^2$, so hat sie die Varianz $\sigma_i^2 = \sigma^2 / n_i$, und man wählt $w_i = n_i$. Angepasst wird dann, indem man statt der Residuenquadrate die gewichtete Summe minimiert:

$$\sum_{i=1}^{n} w_i (y_i - \hat y_i)^2$$

## Beispiel

Die Antwort sei der Notenschnitt einer Gruppe, die Streuung einzelner Noten $\sigma = 10$. Gruppe A hat $n_A = 4$ Personen, Gruppe B $n_B = 100$. Die Varianzen der Schnitte sind:

$$\sigma_A^2 = \frac{100}{4} = 25 \qquad \sigma_B^2 = \frac{100}{100} = 1$$

Der Schnitt von A streut fünfmal so weit wie der von B, deshalb bekommt B das Gewicht $100$ und A das Gewicht $4$.

## Grenzen

Die Transformation der Zielgröße ändert, was die Koeffizienten bedeuten: Sie beschreiben dann die Wirkung auf $\log Y$ oder $\sqrt Y$. Außerdem kann eine leichte Nichtlinearität bestehen bleiben, die man eigens prüfen muss.

## Zusammenhänge

- Erkannt wird die Trichterform im [[Residuenplot auswerten|Residuenplot]].
- Bei Zählungen wie den stündlichen Fahrradausleihen wächst die Streuung mit dem Mittelwert. Die [[Poisson-Regression]] baut diesen Zusammenhang ins Modell ein, statt ihn nachträglich auszugleichen.
- Die Transformation der Zielgröße ist eine [[Variablentransformation]].
- Gewichtete kleinste Quadrate sind eine Abwandlung von [[Ordinary Least Squares|OLS]], das alle Punkte gleich behandelt.

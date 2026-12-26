---
type: konzept
form: mechanismus
fach: statistik
thema: "[[Regressionsdiagnostik]]"
quelle:
  - raw/An-Introduction-to-Statistical-Learning-with-Applications-in-Python Trevor-Hastie.pdf
aliases:
  - Multikollinearität
  - Collinearity
  - Multicollinearity
tags:
  - statistik
  - regression
erstellt: 2026-12-23
aktualisiert: 2026-12-23
---
## Kollinearität

Kollinearität liegt vor, wenn zwei oder mehr Eingaben eng miteinander zusammenhängen, etwa das Kreditlimit und die Bonitätsnote. Steigen sie fast immer gemeinsam, lässt sich aus den Daten kaum trennen, welche von beiden die Zielgröße beeinflusst. Die einzelnen Koeffizienten werden dann sehr unsicher, obwohl das Modell als Ganzes gut passen kann.

## Motivation

Wer wissen will, was das Limit allein bewirkt, braucht Daten, in denen sich das Limit ändert, während die Bonitätsnote gleich bleibt. Kommen solche Fälle kaum vor, kann die Regression die Frage nicht beantworten, egal wie viele Zeilen die Tabelle hat.

## Ausgangslage

Im Kredit-Datensatz sind Limit und Rating fast perfekt korreliert, Limit und Alter dagegen kaum.

## Ablauf

1. Zwei Prädiktoren tragen fast dieselbe Information.
2. Sehr verschiedene Koeffizientenpaare erklären die Daten fast gleich gut: Die [[Ordinary Least Squares#Residual Sum of Squares|Residuenquadratsumme]] hat kein klares Minimum, sondern ein langes, schmales Tal.
3. Schon eine kleine Änderung der Daten verschiebt die beste Schätzung entlang dieses Tals.
4. Die [[Genauigkeit der Koeffizienten#Standardfehler|Standardfehler]] werden groß, die t-Werte klein.
5. Man kann $H_0: \beta_j = 0$ nicht mehr verwerfen: Die [[Hypothesentest durchführen#Teststärke|Teststärke]] sinkt, und ein wichtiger Prädiktor erscheint bedeutungslos.

![[notes/grafiken/Kollinearität - RSS-Höhenlinien.svg]]

Die Linien verbinden Koeffizientenpaare mit gleicher Residuenquadratsumme, der Punkt ist das Minimum. Links sind sie fast Kreise, rechts lange Ellipsen: Entlang der Diagonalen kann man die Koeffizienten stark ändern, ohne dass sich die Anpassung merklich verschlechtert. Einzeln ist jeder Koeffizient unsicher, ihre Summe ist aber gut bestimmt.

### Multikollinearität

Auch drei oder mehr Prädiktoren können gemeinsam voneinander abhängen, ohne dass ein einzelnes Paar stark korreliert. Die Korrelationsmatrix zeigt das nicht.

### Erkennen

Große Beträge in der Matrix der [[Beziehungen visualisieren|Korrelationen]] weisen auf kollineare Paare hin. Auch Multikollinearität findet der [[Varianzinflationsfaktor]].

### Abhilfe

Man streicht einen der betroffenen Prädiktoren. Weil seine Information in den anderen steckt, leidet die Anpassung kaum: Ohne Rating fällt $R^2$ im Kredit-Beispiel nur von $0{,}754$ auf $0{,}75$. Oder man fasst sie zu einem zusammen, etwa als Mittelwert der standardisierten Werte von Limit und Rating.

## Beispiel

Zwei Modelle für die Kreditkartenschuld:

| Modell | Koeffizient Limit | Standardfehler | p-Wert |
|---|---|---|---|
| Alter und Limit | $0{,}173$ | $0{,}005$ | $< 0{,}0001$ |
| Rating und Limit | $0{,}025$ | $0{,}064$ | $0{,}701$ |

Im zweiten Modell ist der Standardfehler mehr als zwölfmal so groß, und das Limit wirkt bedeutungslos, obwohl es im ersten Modell hochsignifikant ist.

## Gegenbeispiel

Alter und Limit hängen nicht sichtbar zusammen. Im ersten Modell sind beide Koeffizienten genau bestimmt.

## Grenzen

Die Vorhersagen innerhalb des beobachteten Bereichs leiden viel weniger als die einzelnen Koeffizienten. Kritisch ist Kollinearität vor allem, wenn man die Wirkung eines Prädiktors deuten will.

## Zusammenhänge

- Gemessen wird das Ausmaß mit dem [[Varianzinflationsfaktor]].
- Bei exakter linearer Abhängigkeit hat die Datenmatrix nicht mehr vollen [[Rang]], und die Koeffizienten sind gar nicht eindeutig.
- Dummy-Variablen für **alle** Stufen einer Kategorie zusammen mit dem Achsenabschnitt wären exakt kollinear, deshalb lässt man eine Stufe weg, wie die [[Kategoriale Prädiktoren|Referenzstufe]].

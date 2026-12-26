---
type: konzept
form: mechanismus
fach: statistik
thema: "[[Regressionsdiagnostik]]"
quelle:
  - raw/An-Introduction-to-Statistical-Learning-with-Applications-in-Python Trevor-Hastie.pdf
aliases:
  - Korrelation der Fehlerterme
  - Tracking
tags:
  - statistik
  - regression
erstellt: 2026-12-23
aktualisiert: 2026-12-23
---
## Korrelierte Fehlerterme

Die lineare Regression setzt voraus, dass die zufälligen Abweichungen der einzelnen Beobachtungen nichts miteinander zu tun haben. Sind sie doch gekoppelt, steckt in den Daten weniger Information, als die Zahl der Zeilen vorgibt. Die Schätzungen wirken dann viel genauer, als sie sind.

## Motivation

Ein Bericht mit schmalen Intervallen und winzigen p-Werten erweckt Vertrauen. Sind die Fehler korreliert, ist dieses Vertrauen nicht gedeckt, und man hält Effekte für belegt, die es vielleicht nicht gibt.

## Ausgangslage

Die Fehlerterme $\varepsilon_1, \dots, \varepsilon_n$ sollen unkorreliert sein. Dann verrät ein positives $\varepsilon_i$ nichts über das Vorzeichen von $\varepsilon_{i+1}$. Die [[Genauigkeit der Koeffizienten#Standardfehler|Standardfehler]] werden unter genau dieser Annahme berechnet.

## Ablauf

1. Benachbarte Fehler sind ähnlich, es zählen also nicht alle Beobachtungen als unabhängige Information.
2. Die berechneten Standardfehler rechnen trotzdem mit voller Information und fallen zu klein aus.
3. Konfidenz- und Prognoseintervalle werden zu schmal. Ein angebliches $95$-%-Intervall trifft in Wahrheit seltener.
4. p-Werte werden zu klein, Koeffizienten erscheinen fälschlich signifikant.

Typische Ursachen sind Zeitreihen, bei denen Messungen zu benachbarten Zeitpunkten oft ähnliche Fehler haben, und gemeinsame Umstände, etwa Personen aus derselben Familie oder mit derselben Ernährung in einer Studie, die Körpergröße aus Gewicht vorhersagt. Erkennen kann man das, indem man die Residuen gegen die Zeit aufträgt: Haben Nachbarn ähnliche Werte, nennt man das **Tracking**, wie im [[Residuenplot auswerten|Residuenplot]].

## Beispiel

Man verdoppelt aus Versehen den Datensatz: Jede Zeile kommt zweimal vor. Die Fehler sind dann paarweise identisch. Die geschätzten Koeffizienten bleiben gleich, aber die Standardfehler werden berechnet, als hätte man $2n$ statt $n$ Beobachtungen. Weil der Standardfehler etwa mit $1/\sqrt{n}$ fällt, schrumpft jedes Intervall um den Faktor $\sqrt 2 \approx 1{,}41$.

Bei $200$ Märkten sei $\mathrm{SE}(\hat\beta_1) = 0{,}0027$. Mit der verdoppelten Tabelle käme etwa $0{,}0027 / 1{,}41 \approx 0{,}0019$ heraus, obwohl keine einzige neue Information dazugekommen ist.

## Gegenbeispiel

Zufällig und unabhängig gezogene Kunden aus einer großen Menge haben in der Regel unkorrelierte Fehler.

## Grenzen

Für korrelierte Fehler gibt es eigene Verfahren, besonders für Zeitreihen. Am besten beugt ein gutes Versuchsdesign vor, denn die Annahme ist für die Regression und viele andere statistische Verfahren wichtig.

## Zusammenhänge

- Betroffen sind die [[Konfidenzintervall|Konfidenzintervalle]] und die [[Hypothesentest durchführen|Tests]], nicht die Schätzwerte selbst im Beispiel.
- Erkannt wird das Problem im [[Residuenplot auswerten|Residuenplot]] gegen die Zeit.

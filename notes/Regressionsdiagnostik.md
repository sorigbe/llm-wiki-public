---
ist-thema: true
fach: statistik
thema: "[[Lineare Regression]]"
quelle:
  - raw/An-Introduction-to-Statistical-Learning-with-Applications-in-Python Trevor-Hastie.pdf
aliases:
  - Modelldiagnose der linearen Regression
tags:
  - statistik
  - regression
erstellt: 2026-12-23
aktualisiert: 2026-12-23
---
## Regressionsdiagnostik

Eine lineare Regression liefert immer Zahlen, auch wenn ihre Annahmen nicht zutreffen. Die Koeffizienten sehen dann genauso ordentlich aus wie sonst, und erst wer nachsieht, merkt, dass sie in die Irre führen. Regressionsdiagnostik ist dieses Nachsehen: die Frage, ob das Modell und die Daten zueinander passen, und was man tut, wenn nicht. Das Thema setzt die [[Lineare Regression]] mit ihren Koeffizienten, Standardfehlern und Tests voraus.

## Die Annahmen hinter den Zahlen

Jede Kennzahl der Regression stützt sich auf Annahmen: Die Beziehung ist linear, die Fehler sind voneinander unabhängig und streuen überall gleich, und keine einzelne Beobachtung und kein Prädiktorenpaar beherrscht das Ergebnis. Bricht eine davon, ist nicht jede Zahl gleich betroffen. Nichtlinearität verfälscht die Vorhersagen selbst. Ungleiche oder gekoppelte Fehler lassen die Schätzwerte brauchbar, aber ihre Unsicherheit falsch. Kollinearität macht einzelne Koeffizienten unzuverlässig, die Vorhersagen oft nicht.

| Problem | Was leidet | Woran man es erkennt |
|---|---|---|
| Nichtlinearität | Vorhersagen und Schlüsse | U-Form in den Residuen |
| [[Korrelierte Fehlerterme]] | Standardfehler zu klein | Tracking über die Zeit |
| [[Heteroskedastizität]] | Standardfehler, Tests | Trichterform |
| [[Ausreißer#Ausreißer in der Regression\|Ausreißer]] | RSE und damit Intervalle | großes studentisiertes Residuum |
| [[High-Leverage-Punkt\|Hebelpunkte]] | die Gerade selbst | große Leverage-Statistik |
| [[Kollinearität]] | einzelne Koeffizienten | hoher [[Varianzinflationsfaktor]] |

## Das Bild der Residuen

Das meiste davon sieht man, wenn man die Residuen aufträgt. Der [[Residuenplot auswerten|Residuenplot]] ist deshalb der erste Schritt: Die Residuen sind das, was das Modell nicht erklärt, und wenn darin noch Struktur steckt, hat es etwas übersehen.

## Zwei Arten von ungewöhnlichen Punkten

Ein [[Ausreißer#Ausreißer in der Regression|Ausreißer]] liegt weit von der Geraden, ein [[High-Leverage-Punkt|Hebelpunkt]] weit von den anderen Eingaben. Ein Ausreißer mit gewöhnlichem $x$ verschiebt die Gerade kaum, bläht aber den [[Residualstandardfehler]] auf und damit alle Intervalle. Ein Hebelpunkt kann die Steigung fast umkehren. Trifft beides zusammen, ist die Lage am gefährlichsten.

## Wenn Prädiktoren sich doppeln

[[Kollinearität]] ist anders als die übrigen Probleme: Sie liegt nicht an den Fehlern, sondern an den Eingaben. Zwei Prädiktoren, die fast dasselbe sagen, lassen sich nicht trennen, und die Standardfehler wachsen. Mehr Zeilen derselben Art helfen wenig, ein Prädiktor weniger hilft oft.

## Ein Durchlauf

Jemand passt die Kreditkartenschuld auf Alter, Rating und Limit an. Die Ausgabe zeigt ein brauchbares $R^2$, aber das Limit ist nicht signifikant. Statt zu schließen, das Limit sei unwichtig, prüft man die Kollinearität: Die [[Varianzinflationsfaktor|VIF-Werte]] von Rating und Limit liegen um $160$. Streicht man Rating, ist das Limit hochsignifikant und $R^2$ fast unverändert. Die Diagnose hat also die Deutung umgekehrt.

## Verbindungen zu anderen Themen

Die [[Lineare Regression]] liefert das Modell, das hier geprüft wird, und bezieht aus diesem Thema, wann man ihren Zahlen trauen darf. Die [[Datenaufbereitung und Datenqualität]] liefert die Frage, woher ein [[Ausreißer]] kommt, bevor man ihn entfernt. Die [[Lineare Algebra]] erklärt das Extremum der Kollinearität: Sind Spalten der Datenmatrix linear abhängig, fehlt der volle [[Rang]], und es gibt keine eindeutigen Koeffizienten.

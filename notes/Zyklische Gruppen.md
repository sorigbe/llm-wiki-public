---
ist-thema: true
fach: mathematik
thema: "[[Gruppentheorie]]"
quelle:
  - raw/Lineare-Algebra Albrecht-Beutelspacher.pdf
aliases: []
tags:
  - lineare-algebra
  - gruppen
erstellt: 2026-12-24
aktualisiert: 2026-12-24
---
## Zyklische Gruppen

Auf einer Uhr mit zwölf Stunden springt man immer wieder um dieselbe Weite weiter. Mit Sprüngen um eine Stunde erreicht man jede Zahl, mit Sprüngen um drei Stunden nur die Zwölf, die Drei, die Sechs und die Neun. Eine Gruppe, die auf diese Weise aus einem einzigen Element entsteht, heißt [[Zyklische Gruppe]]. Hier ist sie die Addition der Reste modulo zwölf.

## Ein Element und seine Potenzen

Greift man in irgendeiner [[Gruppe]] ein Element heraus und verknüpft es immer wieder mit sich selbst, entsteht eine zyklische [[Untergruppe]]. Ihre Größe heißt die Ordnung des Elements. Entweder kommt man nie zum Ausgangspunkt zurück, oder man tut es nach einer kleinsten Zahl von Schritten, und genau so viele Elemente gibt es. Das ist der [[Satz über die Ordnung eines Gruppenelements]]. Auf der Uhr hat der Sprung um drei die Ordnung vier.

## Welche Ordnungen möglich sind

Weil die Potenzen eine Untergruppe bilden, muss die Ordnung nach dem [[Satz von Lagrange für Gruppenelemente]] die Gruppengröße teilen. Zwölf lässt nur die Ordnungen $1, 2, 3, 4, 6$ und $12$ zu. Bei zyklischen Gruppen kommt jede davon auch vor: Der [[Satz über die Untergruppen einer zyklischen Gruppe]] gibt zu jedem Teiler eine Untergruppe an, zum Teiler sechs die geraden Stunden.

Die umgekehrte Sicht zeigt, was zyklisch ausmacht: Die [[Klassifikation der zyklischen Gruppen]] besagt, dass es nur die ganzen Zahlen und die Reste gibt. Die Uhr ist also nicht nur ein Beispiel, sie ist bis auf Namen **die** zyklische Gruppe der Größe zwölf.

## Folgen für das Rechnen mit Resten

Setzt man ein Element so oft ein, wie die Gruppe Elemente hat, ist man sicher wieder am Anfang, denn diese Zahl ist ein Vielfaches seiner Ordnung. Das ist der [[Kleiner Satz von Fermat|kleine Satz von Fermat]]. Auf die [[Prime Restklassengruppe]] angewandt, ergibt er den [[Satz von Euler]]: Die teilerfremden Reste modulo zwölf sind vier Stück, also ist jede ihrer vierten Potenzen eins. Diese Reste bilden übrigens selbst keine zyklische Gruppe, denn jedes von ihnen kehrt schon nach zwei Schritten zurück.

So verbindet das Thema die Gruppentheorie mit der Zahlentheorie: Die Gruppe liefert das Zählargument, die Zahlen die Anwendung.

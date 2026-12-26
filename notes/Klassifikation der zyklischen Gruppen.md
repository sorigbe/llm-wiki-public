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
erstellt: 2026-12-24
aktualisiert: 2026-12-24
---
## Klassifikation der zyklischen Gruppen

Jede zyklische Gruppe ist bis auf die Namen ihrer Elemente eine von zwei bekannten Arten. Entweder sind es die ganzen Zahlen mit der Addition, oder es sind die Reste bei Division durch eine Zahl. Andere gibt es nicht. Wer eine zyklische Gruppe untersucht, darf deshalb einfach mit Zahlen rechnen.

## Motivation

Selten lässt sich eine ganze Klasse von Strukturen vollständig aufzählen. Hier gelingt es: Alles, was über die Zahlen und Reste bekannt ist, gilt für jede zyklische Gruppe, auch für solche aus Drehungen oder komplexen Zahlen.

## Voraussetzung

Sei $G$ eine [[Zyklische Gruppe|zyklische Gruppe]] mit erzeugendem Element $g$.

## Aussage

$G$ ist [[Gruppenhomomorphismus|isomorph]] zu $(\mathbb{Z}, +)$ oder zu $(\mathbb{Z}_n, +)$ für ein $n$.

## Beweisidee

Der Exponent ist die Zahl, die zum Element gehört. Man prüft, dass diese Zuordnung die Verknüpfung erhält und umkehrbar ist.

## Beweis

**Unendlicher Fall.** Hat $g$ unendliche Ordnung, so sei $f : \mathbb{Z} \to G$ mit $f(z) = g^z$. Wegen $g^{a+b} = g^a g^b$ ist $f$ ein Homomorphismus. Er ist surjektiv, weil $g$ erzeugt, und injektiv, weil alle Potenzen verschieden sind.

**Endlicher Fall.** Hat $g$ die Ordnung $n$, so sei $f : \mathbb{Z}_n \to G$ mit $f(r) = g^r$. Weil $g^n = e$ ist, hängt $g^{a+b}$ nur vom Rest von $a + b$ modulo $n$ ab. Also ist $f(a +_n b) = f(a) f(b)$. Nach dem [[Satz über die Ordnung eines Gruppenelements]] sind $g^0, \dots, g^{n-1}$ verschieden und bilden ganz $G$, also ist $f$ bijektiv.

## Beispiel

Die komplexen vierten Einheitswurzeln $\{1, i, -1, -i\}$ werden von $i$ erzeugt. Die Zuordnung $r \mapsto i^r$ ist ein Isomorphismus von $(\mathbb{Z}_4, +)$. So wird aus $i^3 \cdot i^2 = i^5 = i$ die Rechnung $3 + 2 = 1$ modulo $4$. Auch die vier Drehungen eines Quadrats sind isomorph zu $\mathbb{Z}_4$.

## Typische Aufgabenstellungen

- Zu einer gegebenen zyklischen Gruppe den passenden Isomorphismus angeben.

## Grenzen

Zwei Gruppen gleicher Größe müssen nicht isomorph sein: $\mathbb{Z}_{12}^*$ und $\mathbb{Z}_4$ haben je vier Elemente, aber nur die zweite ist zyklisch.

## Zusammenhänge

- Das Ergebnis erinnert an die Vektorräume, wo die Dimension allein bestimmt, um welchen Raum es sich handelt.

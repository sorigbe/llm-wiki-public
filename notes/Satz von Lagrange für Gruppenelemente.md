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
## Satz von Lagrange für Gruppenelemente

In einer endlichen Gruppe ist die Ordnung jedes Elements ein Teiler der Gruppengröße. Wer die Größe der Gruppe kennt, hat also nur wenige Kandidaten zu prüfen. Das folgt unmittelbar daraus, dass die Potenzen eines Elements eine Untergruppe bilden.

## Motivation

Um eine Elementordnung zu finden, müsste man sonst alle Potenzen der Reihe nach bilden. Mit dem Satz genügt es, die Teiler der Gruppenordnung zu testen.

## Voraussetzung

Sei $G$ eine endliche [[Gruppe]] und $g \in G$.

## Aussage

Die [[Zyklische Gruppe|Ordnung]] von $g$ teilt die Ordnung $|G|$ von $G$.

## Beweis

Die Ordnung von $g$ ist die Größe der Untergruppe $\langle g \rangle$. Nach dem [[Satz von Lagrange]] teilt sie $|G|$.

## Beispiel

Die [[Prime Restklassengruppe|Gruppe]] $\mathbb{Z}_{11}^*$ hat $10$ Elemente. Die Ordnung von $3$ kann nur $1, 2, 5$ oder $10$ sein. Es ist $3^2 = 9$ und $3^5 = 243 = 1$, also ist die Ordnung $5$.

## Typische Aufgabenstellungen

- Die Ordnung eines Elements bestimmen, indem man nur die Teiler der Gruppenordnung testet.
- Zeigen, dass eine Gruppe von Primzahlordnung zyklisch ist.

## Grenzen

Zu einem Teiler der Gruppenordnung muss es kein Element mit dieser Ordnung geben: In $\mathbb{Z}_{12}^*$ mit vier Elementen hat keines die Ordnung $4$.

## Zusammenhänge

- Aus dem Satz folgt der [[Kleiner Satz von Fermat|kleine Satz von Fermat]].

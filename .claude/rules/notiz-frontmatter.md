---
paths:
  - "notes/**"
---

# Notiz: Frontmatter

Welche Felder jede Notiz hat und wie sie belegt werden. Gilt für jede Notiz in `notes/`.

## Frontmatter

```yaml
---
type: konzept
form: objekt
fach: mathematik
thema: "[[Reihen]]"
quelle:
  - raw/Mathe 3 Skript Kap.1 -2.pdf
aliases: []
tags: []
erstellt: 2026-11-12
aktualisiert: 2026-11-12
---
```

Eine Themen-Notiz trägt statt `type` und `form` das Feld `ist-thema: true`; beides zusammen gibt es nie.

- Pflicht sind `fach`, `thema`, `quelle`, `aliases`, `tags`, `erstellt` und `aktualisiert` (`thema` darf leer sein, siehe unten); bei einer normalen Notiz dazu `type` und `form`, bei einer Themen-Notiz `ist-thema`. `form` muss zu `type` passen (→ `formen.md`).
- **`fach`:** genau ein Wert aus `ops/faecher.md`. Es ist das Sachgebiet, in dem die Notiz zu Hause ist, gewählt nach dem Inhalt, nie nach dem Modul.
- **`thema`:** „liegt in diesem Thema“, ein Link auf eine Themen-Notiz. Bei einer Themen-Notiz nennt es das Thema, in dem sie liegt; leer heißt, sie ist eine Wurzel. Gehört eine normale Notiz zu mehreren voneinander unabhängigen Themen, wird `thema` eine Liste (ein Thema und das Thema, in dem es liegt, zählen nicht als zwei).
- **Fach und Thema passen zusammen:** `fach` einer Notiz ist das `fach` ihres Themas (`ops/check.py` prüft das, ebenso, dass die `thema`-Kette keinen Kreis bildet). Beziehungen über Fächer hinweg stehen als Link mit Begründung im Text, vor allem in der Themen-Notiz (→ `themen.md`), nicht im Feld `thema`.
- `quelle` ist eine Liste von Pfaden ab Vault-Root, ohne Folie oder Seite: Die Stelle findet der Leser in der Quelle selbst. Die drei früheren Synthesen aus `query` nennen die genutzten Notizen (`notes/….md`); neue entstehen nicht mehr.
- `erstellt`/`aktualisiert` als echte YAML-Daten ohne Anführungszeichen.
- `tags` sind frei: Feinschlagworte sind erlaubt, Modulkürzel nie. Das Sachgebiet steht in `fach`, nicht in den Tags.

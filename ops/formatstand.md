# Formatstand

Wird von `ops/check.py --gesundheit` gelesen. Nur bei echten Regeländerungen anpassen (ein bewegliches Format jagt sich selbst).

Letzte Regeländerung: 2026-12-20

- Das Datum ist der Stand von den Regeln `.claude/rules/notiz-*.md`, den Referenzen `formen.md`, `themen.md`, `klassifikation-*.md` und den Schreibregeln. Notizen, die davor zuletzt geändert wurden und noch Befunde haben, bekommen in der Rangliste einen Zuschlag.
- Aktive Module stehen hier nicht. `check.py` leitet sie aus `ops/LOG.md` ab: Module, aus denen in den letzten 30 Tagen vor dem neuesten Ingest (Tags `ingest`, `ingest-batch`, nicht `migration`) eine Quelle ingestiert wurde. Die Liste steht im Kopf von `ops/GESUNDHEIT.md`.

## Regeln für gezielte Prüfungen

`ops/pflege.py` enthält die maschinenlesbare Zuordnung `REGELN` aus Prüfziel, Form und Version. Erhöhe nur die Version eines inhaltlich geänderten Prüfziels. Das allgemeine Formatdatum dient weiter der Priorisierung der Migration.

| Prüfziel | Maßstab |
|---|---|
| beweisidee | Ist der entscheidende Schritt von den Voraussetzungen zur Aussage nachvollziehbar? |
| grundidee | Wird erkennbar, weshalb das Rechenverfahren funktioniert und wie das Ergebnis kontrolliert werden kann? |
| intuition | Sind die Verknüpfung der Größen und die Interpretation der Formel verständlich? |
| annahmen | Wird deutlich, was das Modell abbildet, vereinfacht und dadurch ausblendet? |
| funktionsweise | Erklärt die Notiz, wie das Werkzeug beim konkreten Einsatz hilft? |
| mentales-modell | Gelingen Orientierung, innere Zusammenhänge, fachliche Verbindungen und gezieltes Nachschlagen? |
| visualisierung | Erleichtert die Darstellung das Verstehen? Eine Grafik ist optional. |
| verstaendlichkeit | Wo fehlt ein Gedankenschritt? Prüfe dabei Einleitung, Lesbarkeit, eingebettete Links und gemeldete technische Hinweise. |

### Auswahl für Lint und Fix

- Bei `befund` unterscheide lokale Korrektur (Standard, auch für ältere Befunde) und Neukonzeption. Beispiel: `python3 ops/pflege.py status "Lineare Algebra" HASH befund "Einstieg setzt das zentrale Konzept voraus" mentales-modell --umfang neufassung`. Der Umfang ändert weder Prüfziel noch Status. `didaktik --umfang neufassung` bzw. `--umfang lokal` filtert gültige Befunde. `--status alle` zeigt auch bereits beurteilte Ziele einer gezielt gewählten Notiz.

`python3 ops/pflege.py didaktik` wählt standardmäßig bis zu fünf Notizen mit bestätigten Befunden oder ungeprüften Zielen. Die Zahl begrenzt Notizen, nicht Prüfziele. Es folgen technische Hinweise und dann weitere offene Prüfungen.

- `satz 5` wird zu `--form satz --limit 5`, `thema "Lineare Algebra"` zu `--form thema --notiz "Lineare Algebra"`. Ein einzelner Titel wird mit `--notiz` gewählt, eine einzelne Regel mit `--regel beweisidee`. Bei mehrdeutigen Namen ausdrücklich `--notiz` verwenden.
- `--status offen` wählt ungeprüfte Ziele, `--status befund` bestätigte Lücken, `--status zurueckgestellt` ungeklärte Fälle. `--alle` gibt die vollständige Liste für den Filter aus. `python3 ops/pflege.py befunde [Code]` listet technische Treffer, etwa `3n`. Die Kurzliste in GESUNDHEIT.md ist eine Vorschau.
- `python3 ops/pflege.py status "Notizname" HASH ausreichend "Begründung" beweisidee` erfasst nur wirklich beurteilte Ziele. Weitere Ziele nur bei gleichem Ergebnis und passender Begründung anhängen. Gültig sind `ausreichend`, `befund`, `verbessert` und `zurueckgestellt`. Bei Befunden und Rückstellungen die betroffene Stelle und den Grund nennen.
- Der Hash stammt aus der Auswahl. Nach eigener Änderung den endgültigen Stand erneut mit `didaktik --notiz "Notizname"` abfragen und gegen den geprüften Text abgleichen. Bei fremden Änderungen neu prüfen. Ergebnisse liegen unter `ops/pruefstand.json`, getrennt nach Notiz und Prüfziel. Eine geänderte Datei oder Regelversion macht die betroffene Beurteilung erneut prüfbedürftig. Nur der rein mechanische Formatlauf überträgt gültige Urteile auf den neuen Hash. Ein fehlender Eintrag bedeutet ungeprüft. Ein automatischer Lauf trifft kein fachliches Urteil.

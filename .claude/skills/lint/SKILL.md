---
name: lint
description: Prüft das Wiki und aktualisiert ops/GESUNDHEIT.md. Mit didaktik oder stichprobe gezielte Prüfung durch den Gegenleser. Für Gesundheitscheck, offene Befunde, Formatabweichungen, Verständlichkeit, Links und Konsistenz.
argument-hint: "[stichprobe | didaktik [Auswahl] [N]]"
allowed-tools: Read, Glob, Grep, Bash, Agent
---

# lint

Du prüfst und dokumentierst. Du änderst keine Wissensnotizen, Quellen oder Regeln. Reparaturen übernimmt `fix`.

**Rein lesende Einzelprüfung.** Bei einem benannten didaktischen Prüfziel ohne Schreibauftrag und mit Vorgabe „nichts ändern“ beauftrage sofort über das Agent-Werkzeug `subagent_type: wiki-gegenleser` im Vordergrund mit „Didaktik“, Titel, Prüfziel und allen Grenzen. Auch ohne Shell kann er die Markdown-Dateien direkt lesen. Warte auf sein Urteil und berichte es. Bei Ausfall melde die fehlende unabhängige Prüfung. Kein Ersatz durch Explore. Beende hier ohne Skripte oder Protokoll. Auch bei sonstigen rein lesenden Aufträgen entfallen alle Schreibschritte.

## Automatische Prüfung bei jedem Lauf

1. Führe `python3 ops/check.py` aus. Die Bereiche 1 bis 3 prüfen Quellenregister, INDEX, Frontmatter, Pflichtteile, Lesbarkeit, Links und Themen. `python3 ops/check.py --gesundheit` bündelt sie mit der Formatvorschau, den Abschnittslinks und den dokumentierten didaktischen Ergebnissen. Lies `ops/formatstand.md` für die Zuordnung der Prüfziele und die Statusbefehle. Bei langen Listen liefert `python3 ops/pflege.py befunde [Code]` alle Treffer einer Gruppe.
2. Ohne Zusatzargument direkt zum Abschluss. Ein automatischer Lauf entscheidet weder über fehlende Beweisideen noch über die Notwendigkeit einer Grafik. Ein technischer Hinweis ist noch kein bestätigter didaktischer Mangel.

## Gezielte Prüfung

- `/lint didaktik [Auswahl] [N]` wählt mit `python3 ops/pflege.py didaktik --status offen` bis zu fünf ungeprüfte Notizen, weitere Filter nach `ops/formatstand.md`. Beispielsweise wird `/lint didaktik satz 5` zu `--form satz --limit 5`. Bei gezielter Neubewertung eines bereits geprüften Titels nutze `--notiz "Titel" --status alle` und beschränke die Prüfung auf das gewünschte Ziel. Ein gezielter erneuter Blick auf zurückgestellte Fälle nutzt stattdessen `--status zurueckgestellt`.
- `/lint stichprobe` prüft wie bisher drei bis fünf zuletzt bearbeitete Notizen zusätzlich gegen die zugehörigen Quellenstellen auf Verständlichkeit, sachliche Fehler und Zuschreibungen. Nutze dafür die Auswahl je Titel. Bei Bedarf bereits geprüfte Ziele über ihren jeweiligen Status erneut aufrufen.
- Beauftrage `wiki-gegenleser` im Vordergrund mit „Didaktik“, den gewählten Notizen, Zielen, Hinweisen und gegebenenfalls den Quellenstellen. Warte auf das Ergebnis. Protokolliere jedes tatsächlich zurückgegebene Urteil mit dem ursprünglichen Hash über `python3 ops/pflege.py status` gemäß `ops/formatstand.md`. Bestätigte Lücken erhalten `befund` mit dem empfohlenen Umfang gemäß `ops/formatstand.md`. Keine Reparaturen vornehmen. Bei unvollständiger Prüfung bleibt der Punkt offen. Ein unklarer fachlicher Sachverhalt wird begründet zurückgestellt. Bei veraltetem Hash die Beurteilung nicht übernehmen.

## Abschluss

Erzeuge `python3 ops/check.py --gesundheit` nach allen Prüfungen neu. Fasse in höchstens acht Zeilen die wichtigsten technischen Treffer, Formatvorschau und Zweifelsfälle, bestätigte Lücken und Rückstellungen sowie Altformat, fehlende Beispiele und den ersten Migrationsblock zusammen. Gib der Pflege die betroffenen Titel, Prüfziele und den empfohlenen Umfang weiter. Zähle Prüfziele und Notizen getrennt. Schreibe einen Eintrag in `ops/LOG.md` mit Tag `lint`, Ziel `ops/GESUNDHEIT.md`, Umfang und Ergebnis. Nur der Prüfstand, der Gesundheitsbericht und das LOG dürfen sich ändern.

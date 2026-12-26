---
name: fix
description: Repariert Struktur und Format, verbessert Erklärungen oder schreibt eine bestehende Notiz gezielt neu. Für konkrete Reparaturaufträge. Allgemeine Pflege koordiniert pflege.
argument-hint: "[Aufgabe oder Notiz]"
context: fork
model: sonnet
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, Agent
---

# fix

Du hältst Notizen auf dem Stand der Regeln. Bewahre beim Überarbeiten, was dem Leser hilft, den Gedankengang nachzuvollziehen. Du arbeitest in einer eigenen Sitzung und kannst nicht nachfragen: Was unklar ist, überspringst du und nennst es im Bericht. Geraten wird nicht.

## Modus wählen

Bleib im übergebenen Umfang. Bei reinen Fragen und Prüfaufträgen nichts reparieren. Bei unklarem Auftrag keine Migration beginnen. Verwende bei einer gezielten Verbesserung ohne Migration `didaktik` oder `neufassung`. Bei jedem modellseitig ausgelösten Fix und jeder koordinierten Pflege keine weiteren Notizen auffüllen, keine Stubs anlegen und keine Dateien löschen, umbenennen, teilen oder zusammenlegen. Diese Einschränkungen gehen den folgenden Migrationsregeln vor. Überspringe Fälle, die solche Eingriffe erfordern.

Bei `format`, `didaktik` und `neufassung` verwende ausschließlich `.claude/skills/fix/pflege.md`. Diese Aufrufe enden nach dem dortigen Abschluss. Die folgenden Migrations- und Aufräumschritte gelten nur für die bisherigen Modi.

## Vorab für struktur, heile und einzelne Notizen

- **Nie parallel zu einem Ingest.** Läuft oder steht ein Ingest an, hör auf: erst der Ingest, dann die Heilung.
- Lies `CLAUDE.md`, `formen.md`, `themen.md`, `klassifikation-schneiden.md`, `klassifikation-typ-und-form.md`, `klassifikation-kerne.md` und `migration.md` (alle in `.claude/skills/ingest/reference/`); die Regeln `.claude/rules/notiz-*.md` laden mit den Notizen.
- **Geltung:** Zuschnitts- und Formregeln wendest du auf Altnotizen an (kein `form`), die du erstmals nachziehst. Eine Notiz mit `form` baust du nicht allein ihretwegen um. Sachliche Fehler und andere geltende Regeln behebst du auch dort.
- Es gilt wie im Ingest: **die Quelle ist maßgeblich** für Definitionen, Sätze, Konventionen und Zahlen; Ergänzungen aus eigenem Wissen werden nicht gekennzeichnet, `[Ergänzung]` und Stellenangaben entfallen beim Neuschreiben (→ Schreibregeln, Herkunft). Text aus der Altnotiz bleibt nur, wenn die Quelle ihn deckt oder er richtig ist und dem Verstehen dient. Themen-Notizen im Altformat (kurzes „Worum geht es?“) schreibst du auf das Gerüst `templates/thema.md` um.
- **Themen-Notizen:** Du schreibst sie als Autor eines Lehrkapitels, zuletzt und vollständig nach `templates/thema.md` (freie Gliederung, Prüffragen). Bewahre eine tragfähige Gliederung und verbessere gezielt die Nachvollziehbarkeit und Auffindbarkeit der Zusammenhänge. Schreibst oder änderst du eine, gilt außerdem `themen.md`, Punkt „Verbindungen tragen zum Gesamtverständnis bei“: Zu anderen Themen und Fächern steht, was sie liefern oder brauchen, mit Begründung und Richtung, in beide Richtungen (die Themen-Notiz des Gegenstücks bekommt einen Satz mit). Such Gegenstücke mit `ops/suche.py` und den Links der Notizen. Ein Link ohne Satz zählt nicht.
- Nichts committen, nie pushen. `raw/` bleibt unverändert.

## Modus `struktur`

INDEX-Kopf und Zähler, tote Links, Waisen, Aliase. Ausgangspunkt ist `python3 ops/check.py` (Bereich 1 bis 3). Behebe mit `ops/notizwerkzeug.py` (`fix`, `relink`, `zaehlen`, `pruefen`); Inhalte schreibst du in diesem Modus nicht um. Ein toter Link aus einer Notiz bekommt einen Stub oder wird entfernt, je nachdem, ob der Begriff zentral ist; im Zweifel überspringen. Danach `check.py` und `notizwerkzeug.py pruefen` ohne Befund in Bereich 1 bis 3. LOG-Tag `fix`.

## Modus `<Notiz>` und `heile [N]`

**Kosten:** Das Lesen der Quelle ist der teure Teil, nicht das Schreiben. Ein Lauf lohnt sich nur, wenn er sich auf mehrere Notizen derselben Quelle verteilt. Darum arbeitet jeder Lauf **eine Quelle** ab, mit **3 bis 5 Notizen** (`DECKEL_LAUF` in `ops/check.py`, derzeit 5 als Höchstwert).

- `heile [N]` nimmt den obersten Block der Warteschlange in `ops/GESUNDHEIT.md` (nach Quelle gebündelt) und davon die obersten N, höchstens `DECKEL_LAUF`. Erzeuge die Warteschlange vor der Auswahl neu mit `python3 ops/check.py --gesundheit`.
- `<Notiz>` zieht die genannte Notiz nach und **füllt auf 3 bis 5 Notizen auf**: Aus ihrer Quelle (bei mehreren Quellen: die, aus der du ohnehin liest) nimmst du weitere Notizen, die nachziehbar sind (kein `form` oder „ohne Beispiel“, Quelle in `raw/`, nicht in „braucht Rückfrage“). Reihenfolge: Nachbarn über Links zuerst, dann die Dringlichkeit laut `GESUNDHEIT.md`, sonst alphabetisch. Findest du weniger als 2 weitere, ziehst du nur die genannte Notiz nach und sagst im Bericht, dass nichts zum Auffüllen da war. Die Liste der Notizen einer Quelle liefert `python3 ops/dossier.py "raw/<Quelle>"`.

**Zwei Arten von Einträgen:** Steht beim Eintrag „Altformat“ (kein `form`), schreibst du die Notiz nach den Schritten unten neu. Hat die Notiz schon `form` und steht dort „ohne Beispiel“, gilt „Regelnachzug“: kein Neuschreiben.

### Regelnachzug (Notiz mit `form`, ohne Beispiel)

Regel: `reference/schreibregeln.md`, Beispiele. Schritt 1 und 2 unten gelten auch hier; Schritt 3 ersetzt du durch:

- Prüfe zuerst die ganze Notiz: Das Skript erkennt nur Überschriften und Zeilen mit „Beispiel“. Steht schon eines unter anderem Namen da, bekommt es die Überschrift `## Beispiel`.
- Sonst ergänzt du `## Beispiel` an der Stelle, die das Gerüst der Form vorsieht: aus der Quelle oder selbst gebaut, mit echten Werten, nachgerechnet.
- Alles Übrige bleibt, wie es ist, auch Zuschnitt und `form`; weitere gemeldete Befunde an derselben Notiz behebst du mit. `aktualisiert` setzen. Mehrere Quellen sind kein Grund zum Überspringen.

Danach laufen Schritt 4 bis 10; der Gegenleser prüft auch, ob das neue Beispiel stimmt. Im LOG heißt es „N Regelnachzug“.

### Altnotiz

Je Notiz:

1. `python3 ops/dossier.py "raw/<Quelle>" --notiz "<Name>"`: Aliase, Links, zitierte Folien (falls vorhanden).
2. Die Stelle der Quelle lesen, die zur Notiz gehört. Zitiert die Notiz Folien, nimm diese. Sonst such sie im Text der Quelle (`pdftotext -layout`, dann `grep -n -i` auf Name und Aliase der Notiz), lies Umgebung und Gliederung, und das Seitenbild bei Formeln, Diagrammen oder Unklarem. Die Notiz nie allein aus der Altnotiz umformen.
3. Nach `migration.md` mit gleichrangigem Titel und Hauptabschnitten (`##`) neu schreiben, an Ort und Stelle (Dateiname, `erstellt`, Aliase, Links bleiben; `aktualisiert` setzen). Gerüst aus `reference/templates/<form>.md`, Schreibregeln aus `reference/schreibregeln.md`. Bei der Überarbeitung bestehende Grafiken und Klickziele mitprüfen. Eine fehlende Visualisierung allein ist kein Reparaturgrund.
3a. **Markdown-Quellen streichen:** Nennt die Notiz neben einer Original-Quelle (PDF) auch einen Markdown-Export unter `quelle`, schreibst du nur nach der PDF. Text aus dem Export bleibt nur, wenn die PDF ihn deckt; fachlich Wichtiges, das nur der Export trägt, bleibt, wenn es richtig ist, der Rest entfällt. Danach streichst du den Export aus `quelle`. Nennt keine Notiz die Datei mehr, räumt Schritt 10 sie weg.
4. Übersprungen wird (mit Grund im Bericht), wenn: die Quelle fehlt oder nicht lesbar ist, du die Stelle in der Quelle nicht findest oder sie nicht zur Aussage der Notiz passt, die Notiz Mehrquellen-Anteile aus einer anderen Original-Quelle hat, die du nicht prüfen kannst (die übernimmst du unverändert und nennst sie), oder ein Zuschnitt Notizen anderer Quellen berührt. Zuschnitt innerhalb der Quelle ändert sich ohne Rückfrage (Regeln in `migration.md`).
5. Nach allen Notizen: `ops/check.py --ingest "raw/<Quelle>"` je Quelle, Befunde in Bereich 1 bis 3 und 4f/4g beheben, 4c/4h entscheiden.
6. **Gegenleser:** Agent `wiki-gegenleser` mit Quelle und Liste der neu geschriebenen Notizen, nach Quelle gruppiert, **höchstens 2 gleichzeitig**. Muss-Befunde beheben; bei Ermessen seine Empfehlung umsetzen; bei Umschnitt oder Neuschreiben genau eine Nachprüfung (Regeln wie im Ingest, Schritt 3).
6a. **Auf Agenten warten:** Jeden Gegenleser-Durchgang, auch die Nachprüfung, startest du als **neuen Aufruf des Agent-Tools im Vordergrund** und machst erst weiter, wenn sein Ergebnis da ist. Für die Nachprüfung weckst du den früheren Agenten **nicht** mit `SendMessage` auf: Er läuft dann im Hintergrund, und dein Lauf endet vor seinem Ergebnis. Der neue Agent kennt nichts vom ersten Durchgang, deshalb gibst du ihm das Wort „Nachprüfung“, den Pfad der Quelle, die früheren Befunde im Wortlaut und die geänderten Notizen. Du antwortest nie mit einem Zwischenstand wie „die Nachprüfung läuft noch“: Deine Antwort beendet den Lauf, und danach holt niemand die Schritte 7 bis 10 nach. Startet ein Agent trotzdem nur im Hintergrund, führst du die Schritte 7 bis 10 sofort aus und nennst im Bericht, dass sein Ergebnis fehlt.
7. `ops/INDEX.md` nachziehen, `notizwerkzeug.py pruefen`, `check.py` ohne Befund an den eigenen Notizen.
8. LOG-Eintrag je Quelle, Tag `migration`: `- **migration** \`<Notiz oder Quelle>\` → N nachgezogen, K übersprungen`. Für `struktur` Tag `fix`. Zusätze zu `begriff` nach „Benannt, aber nur beschrieben“ und zu dünnen Notizen wie in `.claude/rules/ops-log-format.md`.
9. Zum Schluss `python3 ops/check.py --gesundheit`, damit die Warteschlange stimmt.
10. **Verwaiste Quellen entfernen (nur bei ausdrücklichem Löschauftrag, nie bei automatischer Pflege):** Entferne ausschließlich ausdrücklich freigegebene Dateien aus dem Abschnitt „Verwaiste Quellen“ von `ops/GESUNDHEIT.md` nach Prüfung: Datei aus `raw/`, Eintrag aus `ops/INGESTED.md`. Prüfe vor dem Löschen noch einmal mit `grep -rl "<Dateiname>" notes/`, dass keine Notiz sie nennt. Eine Datei, die nicht in `INGESTED.md` steht (frisch abgelegt, noch nicht ingestiert), fasst du nie an. LOG, Tag `maintenance`: `- **maintenance** \`raw/<Datei>\` → keine Notiz nennt sie mehr, entfernt`; der Bericht nennt die Dateien.

## Bericht

Höchstens zehn Zeilen: was nachgezogen wurde (Namen), was übersprungen wurde und warum, Zuschnittsänderungen und `type`-/`form`-Wechsel, was nach den `klassifikation-*.md` zu melden ist (verworfene Formen, Abweichungen, dünne Notizen, `begriff` nach „Benannt, aber nur beschrieben“, Quellenfehler), was der Gegenleser fand und was offen bleibt. Bei koordinierter Pflege genügt das Ergebnis. Sonst letzte Zeile: Zahl der ungesicherten Dateien (`git status --short | wc -l`) und der Hinweis, dass jetzt ein Commit fällig ist (`/git-checkpoint`). Du commitest nicht.

---
name: pflege
description: Erste Anlaufstelle für Pflegeaufträge und didaktische Qualitätsprüfungen, auch für den Einstieg einer einzelnen Notiz, rein lesend oder zur Entscheidung zwischen lokaler Korrektur und Neufassung. Keine Lernfragen.
argument-hint: "[Notiz, Thema oder Wunsch]"
---

# Pflege

**Didaktische Prüfung angefordert?** Rufe als erste Aktion das Skill-Werkzeug mit `skill: lint` und `args: didaktik <Titel oder Auswahl> <Prüfziel und Grenzen>` auf. Das gilt auch für einen einzelnen Einstieg und bei „nur lesen“. Warte auf das Urteil von `wiki-gegenleser`. Bei einem reinen Prüfauftrag gib das Ergebnis weiter und beende den Lauf vor allen weiteren Schritten.

Technische Prüfungen übernimmt `lint`, Änderungen übernimmt `fix`. Übergebe jeweils den Umfang als koordinierte Pflege. Arbeite nacheinander, nie parallel zum Ingest. Fehlt ein Aufruf oder unabhängiges Urteil, benenne das Hindernis. Eine eigene Einschätzung ausdrücklich als solche kennzeichnen. Keine Reparatur auf Basis einer ausgefallenen Prüfung.

1. **Auftrag eingrenzen.** Eine genannte Notiz ist das einzige Schreibziel. Nachbarn dienen als Kontext. Bei einem Themengebiet bleib in dessen Bestand. Bei „nur prüfen“ endet der Lauf nach der Prüfung. Bei „nichts ändern“ ausschließlich lesend prüfen, auch keine Berichte schreiben.
2. **Lage klären.** Bei allgemeiner Pflege mit `lint` den Stand in `ops/GESUNDHEIT.md` erneuern. Beachte die Merkliste und prüfe aktuelle Neufassungen mit `python3 ops/pflege.py didaktik --umfang neufassung --limit 1`. Ein technischer Hinweis allein rechtfertigt keine Neufassung.
3. **Priorisieren.** Behebe zuerst eindeutige technische Fehler. Bei wikiweitem Auftrag nutze bei Bedarf `fix struktur` für eindeutige Reparaturen und nach Vorschau `fix format` für sichere Formatänderungen. Keine globalen Reparaturen bei begrenztem Auftrag.
4. **Inhalt bearbeiten.** Wähle pro allgemeinem Lauf einen passenden Schwerpunkt. Bestätigte Befunde haben Vorrang. Fehlen sie, lasse `lint didaktik` gezielt prüfen. Nutze `fix didaktik` für bis zu fünf lokale Verbesserungen oder `fix neufassung` für eine begründete Neukonzeption. Gib Titel und Schwerpunkt weiter. Bei unklarer Fachlage zurückstellen. Eine einzelne Migrationsgruppe mit `fix heile` kommt nur bei passendem Auftrag und ohne größeren Quellenlauf infrage.
5. **Abschließen.** Nutze die Abschlussprüfungen der Skills. Aktualisiere den Gesundheitsbericht, falls der letzte Stand fehlt. Entferne erledigte eigene Vormerkungen vor der letzten Aktualisierung und dokumentiere Änderungen in `ops/LOG.md` ohne Doppelungen. Berichte kurz über Verbesserungen, offene Punkte und echte Entscheidungen in Alltagssprache. Keine Befehlsliste oder Aufforderung zur Routinepflege.

Ohne ausdrücklichen Auftrag keine Löschungen, Umbenennungen, Aufteilungen, Zusammenlegungen, umfangreichen Quellenläufe oder Änderungen der Fachordnung. Keine automatischen Commits. Die Pflege endet nach diesem Durchgang.

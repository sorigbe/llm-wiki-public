import sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
def rep(old, new):
    global t
    assert t.count(old) == 1, old[:60]
    t = t.replace(old, new)

rep("# Entwurf v5: Wissen einordnen", "# Entwurf v6: Wissen einordnen")
rep("Stand: noch nicht getestet, noch nicht Teil der Wiki-Regeln.",
    "Stand: v5 wurde in zwei Runden selbst getestet. Die Änderungen von v6 sind **noch nicht neu getestet** und noch nicht Teil der Wiki-Regeln.")

# R1 (geändert) und R2
rep("- Was nur [Ergänzung] hergibt, zählt nicht.",
    "- **Sätze:** Stellt die Quelle eine Aussage als Satz mit eigener Voraussetzung und Aussage hin, wird sie eine eigene `satz`-Notiz, wie es im Wiki heute gilt, auch wenn sie nur eine Sache betrifft.\n"
    "- **Ausgangsverfahren:** Ein Verfahren, das die Quelle allein als Ausgangspunkt für ein anderes zeigt, bleibt Abschnitt in dessen Notiz, solange keine Quelle es eigenständig behandelt.\n"
    "- Was nur [Ergänzung] hergibt, zählt nicht.")
rep("- **Listen:** Gleichartige Einträge bleiben zusammen. Erfüllt ein Eintrag selbst die Bedingung, wird er eine eigene Notiz; in der Liste bleiben eine Zeile und der Link.",
    "- **Listen:** Gleichartige Einträge bleiben zusammen. Ein Eintrag wird nur dann eine eigene Notiz, wenn die Quelle ihn **einzeln ausarbeitet** (eigene Begründung, eigener Beweis oder eigenes Vorgehen) und er die drei Bedingungen erfüllt. Ein eigenes Bild oder ein bis zwei Sätze genügen nicht. In der Liste bleiben dann eine Zeile und der Link.")

# R8
rep("## 1b. Was nicht ins Wiki gehört",
    "**Abgesetzter Stoff** (etwa grau gedruckter Text) wird wie anderer Quellenstoff geschnitten und eingeordnet. Die Notiz vermerkt, dass die Quelle ihn absetzt. Erklärt die Quelle, was die Absetzung bedeutet, gilt diese Erklärung.\n\n## 1b. Was nicht ins Wiki gehört")

# R7
rep("| sagen, wie etwas sein oder gehandhabt werden soll (Leitsätze, Praktiken, Gütekriterien) | prinzip |",
    "| sagen, wie etwas sein oder gehandhabt werden soll (Leitsätze, Praktiken, Qualitätsanforderungen) | prinzip |")
rep("| sind Rechenausdrücke zum Nachschlagen | formel |",
    "| sind Rechenausdrücke zum Nachschlagen, auch Maße, mit denen man Güte berechnet | formel |")

# R3 (entschieden) und R5
rep("## 4. Trennfragen über Gruppen und Typen hinweg",
    "### Benannt, aber nur beschrieben\n"
    "Entschieden am 2026-11-25. Ein benannter Ansatz, Vorgang oder Aufgabenbereich, den die Quelle nur beschreibt (was er ist, wozu er dient, was dazugehört), wird `begriff`, **auch wenn die Typfragen Konzept sagen**.\n"
    "1. Zuerst Gegenprobe: Lässt sich der Kern von objekt, struktur, prinzip, klassifikation, modell oder mechanismus aus der Quelle füllen? Dann diese Form.\n"
    "2. Zweck, Aufgaben und eine bloße Aufzählung dazugehöriger Dinge sind Beschreibung. Eine Eigenschaft im Sinn von objekt ist eine Aussage darüber hinaus, mit der man etwas begründen oder folgern kann.\n"
    "3. Erst wenn kein Konzeptkern füllbar ist: `begriff`. Die Beschreibung stammt aus der Quelle und darf Abschnitte oder eine Tabelle haben.\n"
    "4. In der Rückmeldung wird der Fall genannt. Spätere Quellen lösen die Prüfung nach Abschnitt 6 aus.\n\n"
    "Die Regel gilt nicht für Abläufe, die genug zum Handeln geben, und nicht für Einheiten, die nach 1a nur Abschnitt sind.\n\n"
    "## 4. Trennfragen über Gruppen und Typen hinweg")
rep("| begriff | Definition oder Abgrenzung der Benennung | |",
    "| begriff | Definition, Abgrenzung oder Beschreibung der Benennung | |")
rep("| modell | Elemente und ihre Beziehungen | Annahmen |",
    "| modell | Elemente und ihre Beziehungen, **beide aus der Quelle**. Eine Reihenfolge, die die Quelle zeigt, ist eine Beziehung. Eine selbst hergestellte Verbindung zwischen getrennten Listen ist keine. | Annahmen |")

# R9
rep("## 7. Eine Notiz, eine Hauptform",
    "Passen nach der Neuprüfung zwei Formen, gilt die, deren Kern den größeren Teil des Quellenstoffs zu dieser Einheit trägt. Die Nachbarform wird in der Rückmeldung genannt. (Ungeprüft.)\n\n## 7. Eine Notiz, eine Hauptform")

# R6
rep("## 9. Offen, im Test zu prüfen",
    "## 8a. Pflichtteil „Grenzen oder Gegenbeispiel“\n"
    "Er ist nur Pflicht, wenn die Quelle etwas hergibt **oder** eine Verwechslung naheliegt, vor der er schützt. Im zweiten Fall darf er [Ergänzung] sein. Sonst entfällt er. Bei der Übernahme ins Wiki müssen templates.md, die betroffenen Gerüste und `ops/check.py` gemeinsam geändert werden.\n\n"
    "## 9. Offen, im Test zu prüfen")
rep("- Templates: Wo erzwingt ein Pflichtabschnitt Fülltext, wo fehlt ein Platz?",
    "- Templates: Wo erzwingt ein Pflichtabschnitt Fülltext, wo fehlt ein Platz? Bekannt: struktur hat keinen Platz für Eigenschaften. Das Pflichtbeispiel bei modell kann nur ein Verfahrensergebnis hergeben.\n"
    "- Wird `begriff` zum Sammelbecken? Besonders bei beschriebenen Geschäftsprozessen.\n"
    "- Prozeduren: Darf ein Zahlenbeispiel eine falsche Aussage der Quelle widerlegen?\n"
    "- Dünne Stücke ohne zugehörige Einheit (Beschaffungsprozess in ISG 09).")
open(dst, "w", encoding="utf-8").write(t)

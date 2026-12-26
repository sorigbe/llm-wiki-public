import sys
S=sys.argv[1]
t=open(S+"/Entwurf-Klassifikation-v4.md",encoding="utf-8").read()
def sub(old,new):
    global t
    assert t.count(old)==1,(old[:60],t.count(old))
    t=t.replace(old,new)
sub("# Entwurf v4: Wissen einordnen","# Entwurf v5: Wissen einordnen")
sub("""Sie bekommt eine **eigene Notiz**, wenn ihr Kern füllbar ist und mindestens eines gilt:
- **Eigener Gehalt:** Die Quelle gibt wesentlich mehr her als Benennung oder Definition, etwa Begründung, Eigenschaften mit Folgen, nachvollziehbare Schritte oder Beziehungen, die erklärt werden.
- **Eigener Gebrauch:** Die Quelle oder das Wiki braucht sie auch außerhalb dieses Zusammenhangs, sodass andere Notizen auf sie verweisen.
""","""Sie bekommt eine **eigene Notiz**, wenn alle drei Bedingungen gelten:
- Ihr **Kern** ist füllbar.
- **Eigener Gehalt:** Die Quelle gibt wesentlich mehr her als Benennung oder Definition, etwa Begründung, Eigenschaften mit Folgen, nachvollziehbare Schritte oder Beziehungen, die erklärt werden.
- **Für sich verständlich** (Testhypothese P1): Man versteht die Einheit, ohne die Einheit zu lesen, zu der sie gehört. Dass sie deren Begriffe verlinkt, ist erlaubt.

**Eigener Gebrauch** (Testhypothese P2) erzwingt allein keine Notiz: Andere Notizen können auf einen Abschnitt verlinken. Er hilft nur im Zweifel.
""")
sub("- **Listen:** Gleichartige Einträge","""- **Vergleiche:** Liefert eine Gegenüberstellung vor allem den Inhalt einer der verglichenen Sachen, bleibt sie Abschnitt von deren Notiz. Eine eigene Vergleichsnotiz gibt es nur, wenn beide Seiten ohne den Vergleich eigene Notizen sind und er darüber hinaus etwas liefert.
- **Aufgaben:** Eine einzelne Übungs-, Beispiel- oder Klausuraufgabe ist keine Einheit, auch wenn sie Gegebenes und Gesuchtes nennt. `problem` meint eine im Fach benannte allgemeine Aufgabenstellung, zu der es eigene Lösungsansätze gibt.
- **Listen:** Gleichartige Einträge""")
sub("## 2. Typfragen","""## 1b. Was nicht ins Wiki gehört
- **Prozeduren und Sätze werden nicht durchgespielt:** keine Rechnungen, durchgerechneten Anwendungen, Durchläufe mit Werten, Ergebnisse oder Lösungswege. Beweis und Gegenbeispiel beim Satz bleiben. Pseudocode und Code, die das Verfahren selbst darstellen, bleiben.
- **Typische Aufgabenstellungen** (kein Pflichtteil): Aus Beispielen und Aufgaben der Quelle wird der Anwendungsfall abgeleitet, nicht abgeschrieben. Anwendungsfälle aus eigenem Wissen tragen [Ergänzung].
- Eine **Prozedurnotiz** gibt es nur, wenn die Quelle das Vorgehen trägt. Nennt sie nur die Aufgabe, steht diese bei der Notiz des Gegenstands.

## 2. Typfragen""")
sub("| prinzip | gesetzte Gesetzmäßigkeit, Leitaussage oder zusammengehörige Leitaussagen | |",
    "| prinzip | gesetzte Gesetzmäßigkeit, Leitaussage oder zusammengehörige Leitaussagen | |")
a=t.index("## 6. Offen")
t=t[:a]+"""## 6. Formwechsel
Die Einordnung gilt für den heutigen Wissensstand. Gibt eine spätere Quelle mehr her (Eigenschaften, Sätze, ein Vorgehen), werden Form und Schnitt neu geprüft, auch wenn das Neue in eigenen Notizen steht.

## 7. Eine Notiz, eine Hauptform
Bestätigt am 2026-11-25: Eine Notiz hat genau eine Form, die ihrer tragenden Einheit. Ein kleiner Abschnitt darf anderer Art sein.

## 8. Vorläufiges Gerüst `problem` (nur für den Test)
Einleitung (worum es bei der Aufgabe geht) · Motivation · Gegeben und gesucht · Bedingungen · Warum der naive Weg scheitert (bei Bedarf) · Lösungsansätze mit Links (bei Bedarf) · Typische Aufgabenstellungen entfällt · Zusammenhänge

## 9. Offen, im Test zu prüfen
- P1 und P2: Entstehen zu große oder zu kleine Notizen? "Wesentlich mehr" und "für sich verständlich" bleiben Abwägungen.
- Abläufe: "Zweck" bleibt eine Abwägung.
- Listen und Leitsätze.
- Beobachten: modell/mechanismus, objekt/modell, begriff/objekt, notation/werkzeug/struktur, struktur/werkzeug/mechanismus, rechenverfahren/anleitung, Beweisverfahren, algorithmus-Hinweise bei Wahlfreiheit zusammen mit Korrektheit, formel/modell/objekt.
- Templates: Wo erzwingt ein Pflichtabschnitt Fülltext, wo fehlt ein Platz?

## Bestanden ist eine Probenotiz, wenn
1. man sie beim ersten Lesen versteht,
2. ihr Kern aus der Quelle stammt und Ergänzungen gekennzeichnet sind,
3. Vorgehen, Idee und Voraussetzungen für sich verständlich sind,
4. kein Abschnitt bloß Fülltext ist und nichts Wichtiges fehlt,
5. sie hilft, eine passende Aufgabe in Practice zu lösen.
"""
open(S+"/test-runde1/Entwurf-Klassifikation-v5.md","w",encoding="utf-8").write(t)

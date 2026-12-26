---
paths:
  - "notes/**"
---

# Notiz: Links und Abgrenzung

Links helfen beim Weiterlernen. Der Satz um den Link soll erkennen lassen, wie der verlinkte Begriff zum Gedankengang beiträgt.

## Links und Stubs

- Verlinkt wird mit dem Namen der Notiz und einem Anzeigetext, der zum Satz passt: `[[Funktionale Abhängigkeit|funktionalen Abhängigkeiten]]`. Der Anzeigetext ist kein Alias, er gilt nur für diesen Link. Wie Links im Satz stehen: Schreibregeln, Zusammenhänge und Links.
- Anklickbare Mermaid-Knoten ergänzen die Wikilinks im erklärenden Text. Nutze `internal-link` nur für vorhandene Notizen mit passendem Namen. Reine Ablaufbeschriftungen und SVG-Dateien brauchen keinen Stub (→ Schreibregeln, Diagramme).
- Die Themenzugehörigkeit steht im Frontmatter (`thema`), nicht als Zeile im Text.
- Zeigt ein Link auf einen Begriff ohne Notiz, wird sofort ein Stub angelegt: Frontmatter vollständig (`form` nach bestem Wissen), Tag `stub`, darunter nur Definition oder Kernidee, soweit die Quelle sie hergibt.
- Eine Themen-Notiz erklärt den Zusammenhang im eigenen Text und verlinkt für die Vertiefung. Greife dafür nötige Details in ihrem neuen Zusammenhang auf.
- Wird ein bestehender Abschnitt inhaltlich unverändert benötigt, wird er eingebettet (`![[Notiz#Abschnitt]]`). Wird ein Wissensbestandteil aus einer anderen Perspektive erklärt, in einen neuen Zusammenhang gestellt oder zum Aufbau eines übergeordneten Verständnisses benötigt, darf er eigenständig aufgegriffen werden.

## Was nicht in eine Notiz gehört

Eine Notiz erklärt und hält Wissen fest. Sie prüft den Leser nicht ab und sagt nichts über ihn.

- Aufgaben an den Leser, Abruf-Fragen und Lösungen dazu.
- Übungsblatt- und Klausuraufgaben mit Lösung. Beispiele sind keine solchen Aufgaben: Sie gehören in jede Notiz, auch durchgerechnet (→ Schreibregeln, Beispiele; welche Beispiele eine Form braucht, steht in ihrem Gerüst).
- Lernstand, Fehler, Lücken und alles, was beschreibt, wie gut jemand etwas kann.
- Organisatorisches einer Veranstaltung: Titelfolien, Termine, Bonuspunkte, Syllabus.

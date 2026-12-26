# Fächer

Die kontrollierte Liste für das Feld `fach` (→ `.claude/rules/notiz-frontmatter.md`). `ops/check.py` liest sie: Jeder Wert in `fach` muss hier stehen. Eine Notiz hat genau ein Fach, gewählt nach dem Inhalt, nie nach dem Modul. Die Liste ist flach; was darunter liegt (etwa Maschinelles Lernen), ist ein Thema, kein Fach. Ein neues Fach entsteht nur, wenn ein Thema in keines passt: Zeile mit Abgrenzungssatz ergänzen, mehr ist nicht nötig.

Der Anzeigename steht im Klammerzusatz bei gleichnamigen Begriffen (→ `.claude/rules/notiz-namen.md`), z. B. `Neuron (Neuroscience)`.

| Wert | Anzeigename | Abgrenzung |
|---|---|---|
| `mathematik` | Mathematik | Analysis, lineare Algebra, diskrete Mathematik, Logik als Theorie |
| `statistik` | Statistik | Wahrscheinlichkeit, Schätzen, Testen, Regression als statistisches Modell |
| `algorithmen-und-datenstrukturen` | Algorithmen und Datenstrukturen | Entwurf und Analyse von Algorithmen, Datenstrukturen, Komplexität |
| `programmierung` | Programmierung | Sprachen, Konstrukte, Paradigmen, Python |
| `software-engineering` | Software Engineering | Prozesse, Entwurf, Qualität, Tests, CI/CD |
| `datenbanken` | Datenbanken | Modelle, SQL, Normalisierung, Transaktionen, Data Warehousing |
| `ki` | KI | Maschinelles Lernen, NLP, Textanalyse, Suche und Planung (Themen darin, keine eigenen Fächer) |
| `data-science` | Data Science | Datenaufbereitung, Visualisierung, Zeitreihen, Vorgehen im Datenprojekt |
| `wirtschaftsinformatik` | Wirtschaftsinformatik | Informationssysteme im Unternehmen, Prozessmodellierung |
| `neuroscience` | Neuroscience | Nervensystem, Neuron, Kognition, Wahrnehmung |
| `hardware` | Hardware | Rechnerarchitektur, Schaltungen, Speicher |

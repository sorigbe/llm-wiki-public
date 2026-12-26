# Formen

Nur lesen, wenn eine Form gewählt oder geprüft wird (Ingest, Fix, Gegenleser). Die Regeln zu Frontmatter, Namen und Links stehen in `.claude/rules/`.

## Notiztypen und Formen

`type` ist die Wissensdimension (nach Anderson und Krathwohl), `form` die Art des Wissens darin. Jede Form hat ein eigenes Gerüst (→ `reference/templates/<form>.md`, Überblick in `reference/templates.md`). Metakognitives Wissen gehört nicht ins Wiki, sondern in `MEMORY.md` und die Logs des Moduls.

| `type` | Kernfrage | `form` |
|---|---|---|
| `fakt` | Was ist das? | `begriff` · `formel` · `notation` · `werkzeug` · `regelwerk` |
| `konzept` | Wie und warum hängt das zusammen? | `objekt` · `satz` · `modell` · `struktur` · `klassifikation` · `prinzip` · `mechanismus` · `vergleich` · `fall` · `problem` |
| `prozedur` | Wie führe ich das aus, wann setze ich es ein? | `algorithmus` · `rechenverfahren` · `methode` · `anleitung` · `muster` · `entscheidung` |
| `thema` | Einführung ins Cluster und wie es zusammenhängt | keine Form |

| `form` | Was hineingehört | Beispiele |
|---|---|---|
| `begriff` | Benennung, die benannt, abgegrenzt oder nur beschrieben wird | Attribut, Primärschlüssel, Pseudocode |
| `formel` | Formel, Kennzahl, Metrik, reine Rechenregel ohne Beweis | MSE, Euklidische Distanz |
| `notation` | Notation, Syntax, Modellierungssprache, Diagrammelement | Klassendiagramm, Summennotation |
| `werkzeug` | Tool, Bibliothek, Software | pandas, Cypher |
| `regelwerk` | Norm, Standard, Vorschrift | DSGVO, ISO 27001 |
| `objekt` | Formaler Gegenstand, mit dem man rechnet oder argumentiert | Determinante, Menge, Stetigkeit |
| `satz` | Satz, Theorem, Lemma mit Voraussetzung und Beweis oder Begründung | No-Free-Lunch-Theorem |
| `modell` | Modell, Theorie, Paradigma, Framework | Semiotik-Modell, CRISP-DM |
| `struktur` | Architektur, Datenstruktur, Referenzmodell | Data-Warehouse-Architektur, Binärbaum |
| `klassifikation` | Taxonomie, Typologie, Einteilung | Anforderungsarten |
| `prinzip` | Prinzip, Gesetzmäßigkeit, Grundregel | ACID, DRY |
| `mechanismus` | Wie und warum etwas abläuft | Race Condition, Join |
| `vergleich` | Gegenüberstellung, Trade-off | Vorgehensmodelle im Vergleich |
| `fall` | Fallstudie, konkreter Anwendungsfall | Softwarefehler mit großen Folgen |
| `problem` | Im Fach benannte allgemeine Aufgabenstellung, zu der es eigene Lösungsansätze gibt | Handlungsreisenden-Problem |
| `algorithmus` | Eindeutige Rechenvorschrift | Merge Sort, Gradientenabstieg |
| `rechenverfahren` | Mathematisches Verfahren | Determinante berechnen |
| `methode` | Methode, Prozess, Vorgehensmodell | ELT-Prozess |
| `anleitung` | Technik, Handgriff, Konstruktion | Tabelle anlegen |
| `muster` | Konkrete Lösung für ein wiederkehrendes Problem (Pattern, Heuristik, Anti-Pattern) | Observer |
| `entscheidung` | Kriterium oder Regel zur Verfahrenswahl | Nutzwertanalyse |

Welche Form passt, was eine eigene Notiz wird und wann eine Form wechselt, regeln die Dateien `klassifikation-*.md` (Zuschnitt, Typfragen, Trennfragen, Kerne, Formwechsel). Namen und Folientitel entscheiden dabei nichts; die Beispiele in der Tabelle zeigen nur die Richtung.

- Die Anwendung eines `werkzeug` steht in Prozeduren, sofern sie nach dem Zuschnitt eine eigene Einheit ist.
- Eine Themen-Notiz verlinkt ihre eigenen Notizen und Teilthemen und, wo es Verbindungen gibt, Notizen und Themen anderer Themen und Fächer, jeweils mit Begründung (→ `themen.md`). Sie erklärt die innere Logik des Themas und greift dafür nötige Details gezielt auf (→ `templates/thema.md`). Seiten, die ein ganzes Thema nur auflisten, gibt es nicht; dafür sind die Bases da.

### Neue Formen

Eine Form gibt es nur, wenn ihr Gerüst sich von allen anderen unterscheidet. Passt keine, schlägt der Ingest eine neue vor; sie wird erst benutzt, nachdem sie hier und in `ops/check.py` eingetragen ist.

# llm-wiki

Ein Wissensnetz in [Obsidian](https://obsidian.md), das [Claude Code](https://claude.com/claude-code) aus Quellen schreibt und pflegt. Aus Skripten und Büchern entstehen verlinkte Lehrnotizen zu Konzepten, Prozeduren und Fakten sowie Themen-Notizen, die sie verbinden.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `CLAUDE.md` | Schema und Regeln des Wikis |
| `.claude/` | Skills (`ingest`, `fix`, `lint`, …), Regeln, Gegenleser-Agent |
| `ops/` | Prüf-, Such- und Schreibskripte (Python), Fächerliste |
| `bases/` | Navigation über Obsidian Bases |
| `notes/` | Beispielnotizen: *Regressionsdiagnostik* und *Zyklische Gruppen* |
| `raw/` | eigene Quellen; wird nicht versioniert |

## Benutzung

1. Repo klonen und als Obsidian-Vault öffnen.
2. Eine Quelle (`.md` oder `.pdf`) nach `raw/` legen.
3. Claude Code im Ordner starten und `/ingest` aufrufen.

## Hinweise

- Das Repo enthält nur einen Ausschnitt der Notizen. Links auf Notizen außerhalb der Beispiele laufen ins Leere.
- Die Quellen selbst sind aus urheberrechtlichen Gründen nicht enthalten. Das Feld `quelle` nennt, woraus eine Notiz entstanden ist. Zitate daraus bleiben Eigentum ihrer Urheber.

## Verwandtes Projekt

[study-system](https://github.com/sorigbe/study-system): ein Studienbegleiter auf Basis von Claude Code, der dieses Wiki als optionale Wissensbasis nutzen kann.

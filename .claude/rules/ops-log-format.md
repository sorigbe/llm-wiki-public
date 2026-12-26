---
paths:
  - "ops/**"
---

# LOG-Format & Aufnahme-Kriterium

`ops/LOG.md` ist die menschenlesbare Nachvollziehbarkeit über die gesamte Vault-Historie — unabhängig davon, was git ohnehin zeigen würde.

## Aufnahme-Kriterium

Jede Operation, die Dateien innerhalb des Vaults verändert (`raw/`, `notes/`, `bases/`, `ops/`, `.claude/`, `CLAUDE.md`), bekommt einen LOG-Eintrag.

**Ausnahme:** Operationen, die ausschließlich auf externen Systemen wirken (Notion, Google Calendar) ohne jeden Datei-Fußabdruck im Vault, loggen nicht.

## Tag-Liste

Nur diese Tags verwenden — kein neuer Tag ohne Erweiterung dieser Rule:

| Tag | Bedeutung |
|---|---|
| `ingest` | Einzeldatei-Ingest aus raw/ (inkl. Session-Exports und Lernnotizen) |
| `ingest-batch` | Mehrere Dateien in einem Batch-Ingest |
| `lint` | Gesundheitscheck-Lauf über raw/notes/ops |
| `query` | nur Historie (Skill 2026-11-22 entfernt), nicht mehr verwenden |
| `schema` | Architektur-/Strukturänderung (CLAUDE.md, Verzeichnisstruktur) |
| `build` | Neuer/geänderter Skill, Agent, Rule oder Hook |
| `fix` | Korrektur oder Ergänzung bestehender Inhalte, Struktur-Reparatur (`fix struktur`) |
| `maintenance` | Aufräumen/Reorganisieren ohne inhaltliche Wissensänderung |
| `migration` | Umstellung von Altseiten ins neue Notizformat (2026-11-13 abgeschlossen, ab 2026-11-21 für das Feld `form` fortgesetzt); auch das Nachziehen einzelner Altnotizen durch `fix` und „Mitmigrieren“ |

## Format

```
- **tag** `ziel` → Kurzbeschreibung
```

- `ziel` = Dateiname bei `ingest`/`ingest-batch`/`fix`/`migration`, Artefaktname bei `build` (z.B. `skill:fix`); bei `lint` ist `ziel` `ops/GESUNDHEIT.md`
- Bei `schema`/`query` ohne einzelne Datei: `ziel` durch kurzen Themenbegriff ersetzen
- Zusätze zu `ingest`, `ingest-batch`, `migration` und `fix` (→ `klassifikation-typ-und-form.md`, `klassifikation-schneiden.md`), nur wenn es Fälle gibt, an die Kurzbeschreibung angehängt: `; begriff (nur beschrieben): <Notizen>` und `; dünn: <Notizen>`
- Zusatz zum Umfang bei `ingest` und `ingest-batch` (je Quelle): `; Umfang: Kapitel <Titel>, <Zeichen> Zeichen, ~<Token> Token (Schätzung)`, ohne Seitenangabe. Bei mehreren Kapiteln je Kapitel ein Zusatz. Nur bei „nur Seite a–b“ steht `Seite a–b`, bei einer Quelle ohne Kapitel `ganze Quelle`. Die fertige Zeile liefert `python3 -I ops/umfang.py "raw/<datei>" --log "<Kapitel>"` (oder `--log-seiten a-b`, ohne Wert für die ganze Quelle); sie wird unverändert angehängt, nichts selbst gerechnet.
- Neuer `## DATUM`-Block, falls für das aktuelle Datum noch keiner existiert — sonst Eintrag darunter anfügen

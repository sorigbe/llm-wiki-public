#!/usr/bin/env python3
"""Deterministische Konsistenzprüfung des Vaults.

Deckt die mechanischen Teile von lint vollständig ab (keine Stichproben).
Nur --gesundheit schreibt den Gesundheitsbericht. Ausgabe als Text, gegliedert nach Bereichen,
damit der lint-Skill sie in seinen Bericht übernehmen kann.

Geprüft wird notes/ (Typ und Form: Fakt, Konzept, Prozedur, Thema), streng. Notizen ohne `form`
(Altbestand) werden nach den bisherigen Pflichtteilen je Typ geprüft.

Aufruf: /usr/local/bin/python3 ops/check.py
        /usr/local/bin/python3 ops/check.py --ingest "raw/<datei>" [--ingest "raw/<datei2>" …]
        /usr/local/bin/python3 ops/check.py --offen
        /usr/local/bin/python3 ops/check.py --gesundheit

Mit --offen werden nur die Quellen in raw/ aufgelistet, die noch nicht (vollständig) ingestiert sind
(teilweise ingestierte Bücher und Skripte stehen mit ihrem Kapitelstand in einem eigenen Abschnitt).

Mit --ingest folgt Bereich 4: Hinweise zu den Notizen dieser Quelle (Wortlaut der Definitionen,
Zuschnitt-Signale, ähnliche Namen, Eingriffe in bestehende Notizen). Bereich 1 bis 3 sind Befunde,
Bereich 4 sind Hinweise, die ein Urteil brauchen.
"""
import hashlib
import math
import re
import shutil
import subprocess
import sys
import unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path

try:
    import yaml
except ImportError:  # Fallback: einfacher Parser für flache Felder
    yaml = None

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw"
NOTES = ROOT / "notes"
OPS = ROOT / "ops"
FAECHER = OPS / "faecher.md"
FACH_PFLICHT = True  # Migration (Schritt 4) setzt True: dann ist fehlendes fach ein Befund, vorher nur Info

RAW_EXCEPTIONS = {"LIES-MICH.md"}
TYPES = {"fakt", "konzept", "prozedur", "thema"}
FORMEN = {
    "fakt": {"begriff", "formel", "notation", "werkzeug", "regelwerk"},
    "konzept": {"objekt", "satz", "modell", "struktur", "klassifikation", "prinzip",
                "mechanismus", "vergleich", "fall", "problem"},
    "prozedur": {"algorithmus", "rechenverfahren", "methode", "anleitung", "muster", "entscheidung"},
}
FM_REQUIRED = ["thema", "quelle", "aliases", "tags", "erstellt", "aktualisiert"]

# Pflichtteile je Form (aus .claude/skills/ingest/reference/templates.md, Abschnitt „Pflichtteile“,
# und den Gerüsten in templates/<form>.md). Ein Teil ist ein Textstück oder eines der Kürzel unten.
BEISPIEL, MOTIVATION, ABLAUF = "Beispiel", "Motivation", "Ablauf"
PFLICHT_FORM = {
    "begriff": ["## Definition", "## In einfachen Worten"],
    "formel": ["## Formel", "## Grundidee und Interpretation"],
    "notation": ["## Bedeutung"],
    "werkzeug": ["## Verwendung", "## Einfach erklärt"],
    "regelwerk": ["## Geltungsbereich"],
    "fall": ["## Situation", "## Lehre"],
}
for _f in FORMEN["fakt"]:
    PFLICHT_FORM[_f] = PFLICHT_FORM[_f] + [BEISPIEL]
for _f in FORMEN["konzept"] - {"fall"}:
    PFLICHT_FORM[_f] = [BEISPIEL, MOTIVATION]  # „Grenzen“ ist bedingt (klassifikation-typ-und-form.md, 8) und wird nicht geprüft
PFLICHT_FORM["problem"] = [BEISPIEL, MOTIVATION, "## Gegeben und gesucht", "## Bedingungen"]
for _f in FORMEN["prozedur"]:
    PFLICHT_FORM[_f] = [BEISPIEL, MOTIVATION, ABLAUF]
# Altbestand ohne form: die bisherigen Pflichtteile je Typ
PFLICHTTEILE_ALT = {
    "fakt": ["**Definition", "**In einfachen Worten:**"],
    "konzept": [BEISPIEL],
    "prozedur": [BEISPIEL],
}


def thema_altformat(body: str) -> bool:
    """Nur das frühere Fragenpaar kennzeichnet Altbestand. Kapitelüberschriften sind frei."""
    text = FENCE_RE.sub("", body)
    return all(re.search(r"^\*\*" + re.escape(frage) + r"\*\*", text, re.M)
               for frage in ("Worum geht es?", "Warum ist das relevant?"))


BEISPIEL_RE = re.compile(r"^(#{2,4}\s+[^\n]*(?<!gegen)Beispiel|\*{1,2}[^\n]*(?<!gegen)Beispiel|Beispiel|Ein Beispiel)", re.M | re.I)
MOTIVATION_RE = re.compile(r"^#{2,4}\s+Motivation\b", re.M)
ABLAUF_RE = re.compile(r"^#{2,4}\s+(Vorgehen|Phasen|Lösung|Ablauf)\b", re.M)
LANG_ABSATZ = 900  # Zeichen: ab hier meldet 3d einen Absatz als möglichen Wandtext (Hinweis)
WORTGETREU_RE = re.compile(r"^#{2,4}\s+(Definition|Aussage|Voraussetzung und Aussage|Voraussetzung)\b")
NACKT_RE = re.compile(r"^(?:- )?(?:\*\*Gehört zu:\*\*|Siehe \[\[)", re.M)
# Link(s) in Klammern hinter dem Satz: „([[A]])“, „(→ [[A]])“, „(siehe [[A]], [[B]])“
KLAMMERLINK_RE = re.compile(r"\((?:→|siehe|vgl\.)?\s*\[\[[^\]]+\]\](?:\s*[,;]\s*(?:→\s*)?\[\[[^\]]+\]\])*\)", re.I)
# „siehe [[A]]“ oder „→ [[A]]“ mitten im Satz statt eines Satzes mit Begründung
SIEHE_RE = re.compile(r"(?<=\S\s)siehe\s+\[\[|→\s*\[\[", re.I)
# Alte Labels bleiben auch nach einer isolierten Titelumstellung lesbar.
# Formatabweichungen ermittelt pflege.py getrennt von fehlenden Inhalten.
ALTE_LABELS = {
    "## Definition": "**Definition", "## In einfachen Worten": "**In einfachen Worten:**",
    "## Formel": "**Formel:**", "## Grundidee und Interpretation": "**Interpretation:**",
    "## Bedeutung": "**Bedeutung:**", "## Verwendung": "**Wofür:**",
    "## Einfach erklärt": "**In einfachen Worten:**", "## Geltungsbereich": "**Geltungsbereich:**",
}
TITEL_RE = re.compile(r"\A\s*(#{1,2})[ \t]+[^\n]+(?:\n|\Z)")


def abschnitte(body: str) -> str:
    """Der Notiztitel selbst zählt nie als Pflichtabschnitt."""
    return TITEL_RE.sub("", FENCE_RE.sub("", body), count=1)


def teil_vorhanden(teil: str, body: str) -> bool:
    text = abschnitte(body)
    if teil.startswith("## "):
        name = r"(?:Grundidee und )?Interpretation" if teil == "## Grundidee und Interpretation" else re.escape(teil[3:])
        if re.search(r"^##[ \t]+" + name + r"(?:[ \t]+\([^\n]+\))?[ \t]*$", text, re.M):
            return True
    regex = {BEISPIEL: BEISPIEL_RE, MOTIVATION: MOTIVATION_RE, ABLAUF: ABLAUF_RE}.get(teil)
    if regex:
        return bool(regex.search(text))
    if teil in ("## Voraussetzung", "## Aussage"):
        return bool(re.search(r"\*\*" + teil[3:] + r"\b[^*\n]*:\*\*", text))
    return ALTE_LABELS.get(teil, teil) in text


# Beispielregel (Schreibregeln, Beispiele): Zu jeder Notiz gehört ein Beispiel. Erkannt werden Überschriften und Zeilen
# mit „Beispiel“ (nicht „Gegenbeispiel“, nicht in Codeblöcken). Ob das Beispiel trägt, beurteilt nur der Gegenleser.
def ohne_beispiel(fm: dict, body: str) -> bool:
    """Notiz im neuen Format, der das Pflicht-Beispiel fehlt."""
    if BEISPIEL not in PFLICHT_FORM.get(fm.get("form"), []):
        return False
    if "stub" in [str(t) for t in as_list(fm.get("tags"))]:
        return False
    return not teil_vorhanden(BEISPIEL, body)


def fehlende_pflichtteile(fm: dict, body: str) -> list:
    if ist_thema(fm):
        # Die Überschriften sind frei. Die Gliederung selbst beurteilt der Gegenleser.
        if re.search(r"^##[ \t]+\S", abschnitte(body), re.M):
            return []
        return ["Gliederung mit frei benannten Hauptabschnitten"]
    teile = PFLICHT_FORM.get(fm.get("form")) or PFLICHTTEILE_ALT.get(fm.get("type"), [])
    return [x for x in teile if not teil_vorhanden(x, body)]


WIKILINK_RE = re.compile(r"\[\[([^\]|#]+?)(?:#[^\]|]*)?(?:\\?\|[^\]]*)?\]\]")
FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
ABBREV_RE = re.compile(r"\b(z\. B\.|d\. h\.|u\. a\.|bzw\.|ggf\.|vgl\.|ca\.|Nr\.|evtl\.|usw\.|etc\.|S\.)")
FORMEL_RE = re.compile(r"\$|\\\(|\\\[| = |[∑∫√≤≥≠]")


# ---------------------------------------------------------------- Hilfen

def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def nfc(name: str) -> str:
    """macOS speichert Dateinamen als NFD; für Vergleiche auf NFC normalisieren."""
    return unicodedata.normalize("NFC", name)


def key(name: str) -> str:
    """Vergleichsschlüssel für Notiznamen: NFC, Kleinschreibung (wie Obsidian)."""
    return nfc(name).strip().lower()


def strip_code(text: str) -> str:
    """Code enthält Matrix- oder Index-Notation wie A[[0, 2]], die kein Link ist."""
    return INLINE_CODE_RE.sub("", FENCE_RE.sub("", text))


def find_wikilinks(text: str) -> list[str]:
    return [t.strip() for t in WIKILINK_RE.findall(strip_code(text))]


def split_frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---"):
        return "", text
    end = text.find("\n---", 3)
    if end == -1:
        return "", text
    return text[3:end], text[end + 4:]


def parse_frontmatter(text: str) -> dict:
    block, _ = split_frontmatter(text)
    if not block:
        return {}
    if yaml:
        try:
            data = yaml.safe_load(block)
            return data if isinstance(data, dict) else {}
        except yaml.YAMLError:
            return {"__fehler__": True}
    fm = {}
    for line in block.strip("\n").split("\n"):
        if ":" in line and not line.startswith(" "):
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip()
    return fm


def as_list(val) -> list:
    if val is None or val == "":
        return []
    return val if isinstance(val, list) else [val]


def link_target(val) -> str:
    """'[[Normalisierung]]' oder ['Normalisierung'] (YAML liest [[x]] als Liste) → 'Normalisierung'."""
    while isinstance(val, list) and len(val) == 1:
        val = val[0]
    s = str(val).strip()
    m = re.fullmatch(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]", s)
    return (m.group(1) if m else s).strip()


def faecher() -> dict[str, str]:
    """Wert -> Anzeigename aus ops/faecher.md (die Liste steht nur dort)."""
    out = {}
    for line in read(FAECHER).splitlines():
        m = re.match(r"\|\s*`([a-z0-9-]+)`\s*\|\s*([^|]+?)\s*\|", line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def ist_thema(fm: dict) -> bool:
    """Themen-Notiz: `ist-thema: true`; bis zur Migration gilt auch das alte `type: thema`."""
    return fm.get("ist-thema") is True or fm.get("type") == "thema"


def fm_fehlt(fm: dict) -> list[str]:
    req = list(FM_REQUIRED) + (["fach"] if FACH_PFLICHT else [])
    if fm.get("ist-thema") is not True:
        req.append("type")
    return [k for k in req if k not in fm]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def gather_raw() -> list[Path]:
    return sorted(p for p in RAW.iterdir()
                  if p.is_file() and p.suffix in (".md", ".pdf") and p.name not in RAW_EXCEPTIONS)


def gather_notes() -> list[Path]:
    return sorted(NOTES.glob("*.md")) if NOTES.exists() else []


def link_index(files: list[Path]) -> dict[str, list[Path]]:
    """Obsidian löst [[x]] im ganzen Vault auf; zusätzlich Root- und ops-Dateien."""
    extra = list(ROOT.glob("*.md")) + list(OPS.glob("*.md"))
    idx: dict[str, list[Path]] = {}
    for p in files + extra:
        idx.setdefault(key(p.stem), []).append(p)
    return idx


def resolve(target: str, idx: dict[str, list[Path]]) -> str:
    if re.fullmatch(r"notes/grafiken/[^/]+[.]svg", target):
        return "ok" if (ROOT / target).is_file() else "dead"
    if "/" in target:
        cand = ROOT / (target if target.endswith(".md") else target + ".md")
        return "ok" if cand.exists() else "dead"
    n = len(idx.get(key(target), []))
    return "ok" if n == 1 else ("ambiguous" if n > 1 else "dead")


def rel(p: Path) -> str:
    return nfc(str(p.relative_to(ROOT)))


class Bericht(list):
    """Gleiche Daten für den Terminalbericht und die Bearbeitung über pflege.py."""
    def __init__(self):
        super().__init__()
        self.treffer = {}


def section(out: list[str], label: str, items: list[str], ok: str) -> None:
    if items:
        if isinstance(out, Bericht):
            out.treffer[label.split(".")[0]] = items
        out.append(f"{label} ({len(items)}):\n    - " + "\n    - ".join(items))
    else:
        out.append(f"{label}: ✓ {ok}")


# ---------------------------------------------------------------- Bereich 1

def check_ingested() -> list[str]:
    out = Bericht()
    entries = []  # (name, hash|None)
    for line in read(OPS / "INGESTED.md").splitlines():
        if not line.startswith("- "):
            continue
        name, _, rest = line[2:].partition(" | sha256:")
        entries.append((nfc(name.strip()), rest.strip() or None))
    raw = {nfc(p.name): p for p in gather_raw()}
    names = [n for n, _ in entries]

    # Teil-Ingests tragen eine Kapitelangabe: „Buch.pdf (Kapitel 1)“ meint die Datei „Buch.pdf“
    basis = lambda n: re.sub(r"\s*\(Kapitel[^)]*\)$", "", n)
    names_basis = {basis(n) for n in names}
    section(out, "1a. Phantomeinträge (Datei fehlt in raw/)",
            [n for n in names if basis(n) not in raw], "keine")
    section(out, "1b. Duplikate", sorted({n for n in names if names.count(n) > 1}), "keine")

    mismatch, moved = [], []
    hash_to_raw = None
    for name, h in entries:
        if not h:
            continue
        if name in raw:
            if sha256(raw[name]) != h:
                mismatch.append(f"{name} (Inhalt hat sich seit dem Ingest geändert)")
        else:
            if hash_to_raw is None:
                hash_to_raw = {sha256(p): n for n, p in raw.items()}
            if h in hash_to_raw:
                moved.append(f"{name} → heißt jetzt {hash_to_raw[h]}")
    section(out, "1c. Prüfsumme weicht ab", mismatch, "keine Abweichung")
    section(out, "1d. Umbenannt (gleiche Prüfsumme, anderer Name)", moved, "keine")

    logged = set(re.findall(r"\*\*ingest(?:-batch)?\*\*\s+`([^`]+)`", read(OPS / "LOG.md")))
    # Nur Quellen, die es in raw/ noch gibt: Eine umbenannte Quelle steht im LOG
    # unter ihrem alten Namen und ist unter dem neuen in INGESTED.md eingetragen.
    section(out, "1e. In LOG.md ingestiert, fehlt in INGESTED.md",
            sorted(nfc(l) for l in logged if nfc(l) in raw and nfc(l) not in names_basis), "keine")
    ganze = [(n, h) for n, h in entries if basis(n) == n]  # ohne Kapitelzeilen
    ohne = sum(1 for _, h in ganze if not h)
    out.append(f"1f. Info: {ohne} von {len(ganze)} Einträgen ohne Prüfsumme (Altbestand vor 2026-11-12)")
    return out


# ---------------------------------------------------------------- Bereich 2

def check_index(notes: list[Path]) -> list[str]:
    out = Bericht()
    text = read(OPS / "INDEX.md")
    idx = link_index(notes)
    targets = set(find_wikilinks(text))
    section(out, "2a. Tote Links in INDEX.md",
            sorted(t for t in targets if resolve(t, idx) == "dead"), "keine")
    listed = {key(t.split("/")[-1]) for t in targets}
    section(out, "2b. Notizen ohne INDEX.md-Eintrag",
            [rel(p) for p in notes if key(p.stem) not in listed], "alle eingetragen")
    return out


# ---------------------------------------------------------------- Bereich 3: notes/

def kernidee(body: str) -> str:
    """Einleitung einer Konzept- oder Prozedur-Notiz: der erste Absatz nach dem Titel.
    Alte Notizen mit der Beschriftung **Kernidee:** werden weiter erkannt."""
    m = re.search(r"\*\*Kernidee:\*\*(.*?)(?:\n\s*\n|\Z)", body, re.S)
    if m:
        return m.group(1).strip()
    m = re.search(r"^#{1,2} [^\n]+\n+(.*?)(?:\n\s*\n|\Z)", body, re.M | re.S)
    if not m:
        return ""
    absatz = m.group(1).strip()
    if absatz.startswith(("#", "|", "```", "- ", ">")):
        return ""
    return absatz


def saetze(text: str) -> list[str]:
    text = ABBREV_RE.sub(lambda m: m.group(0).replace(".", "§"), text)
    return [s.replace("§", ".") for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


PLATZHALTER = "‹…›"
MATH_RE = re.compile(r"\$[^$\n]+\$")


def check_notes(notes: list[Path]) -> list[str]:
    out = Bericht()
    if not notes:
        out.append("3. Info: notes/ ist noch leer")
        return out
    faecher_map = faecher()
    idx = link_index(notes)
    data = {}
    for p in notes:
        text = read(p)
        fm = parse_frontmatter(text)
        _, body = split_frontmatter(text)
        data[p] = (fm, body, text)

    # 3a Frontmatter
    fm_issues, ohne_form, ohne_fach, alt_thema = [], [], [], []
    for p, (fm, _, _) in data.items():
        if fm.get("__fehler__") or not fm:
            fm_issues.append(f"{rel(p)}: Frontmatter fehlt oder ist kein gültiges YAML")
            continue
        miss = fm_fehlt(fm)
        if miss:
            fm_issues.append(f"{rel(p)}: fehlt {', '.join(miss)}")
        typ, form = fm.get("type"), fm.get("form")
        if fm.get("ist-thema") is True:
            if typ or form:
                fm_issues.append(f"{rel(p)}: ist-thema zusammen mit type oder form")
        elif typ == "thema":
            alt_thema.append(rel(p))
            if form:
                fm_issues.append(f"{rel(p)}: Themen-Notiz mit gesetzter form")
        elif typ not in TYPES:
            fm_issues.append(f"{rel(p)}: type '{typ}' ungültig")
        elif typ in FORMEN:
            if not form:
                ohne_form.append(rel(p))
            elif form not in FORMEN[typ]:
                fm_issues.append(f"{rel(p)}: form '{form}' passt nicht zu type '{typ}'")
        fach = fm.get("fach")
        if not fach:
            ohne_fach.append(rel(p))
        elif str(fach) not in faecher_map:
            fm_issues.append(f"{rel(p)}: fach '{fach}' steht nicht in ops/faecher.md")
        for q in as_list(fm.get("quelle")):
            datei = q.get("datei") if isinstance(q, dict) else q
            if not datei:
                fm_issues.append(f"{rel(p)}: quelle ohne datei")
            elif not (ROOT / str(datei)).exists():
                fm_issues.append(f"{rel(p)}: quelle existiert nicht ({datei})")
        if not ist_thema(fm) and not as_list(fm.get("thema")):
            fm_issues.append(f"{rel(p)}: normale Notiz ohne thema")
    if FACH_PFLICHT:
        fm_issues += [f"{x}: fehlt fach" for x in ohne_fach]
    section(out, "3a. Frontmatter", fm_issues, "vollständig, alle Quellen vorhanden")
    out.append(f"3a2. Info: {len(ohne_form)} Notizen ohne form (Altbestand, bis zur Migration ohne Befund)")
    if not FACH_PFLICHT:
        out.append(f"3a3. Info: {len(ohne_fach)} Notizen ohne fach (bis zur Migration ohne Befund)")
    if alt_thema:
        out.append(f"3a4. Info: {len(alt_thema)} Themen-Notizen mit altem `type: thema` statt `ist-thema: true` (Migration)")

    # 3b Pflichtteile je Form (Altbestand ohne form: je Typ), Stubs ausgenommen
    teile, thema_alt = [], []
    for p, (fm, body, _) in data.items():
        if "stub" in [str(t) for t in as_list(fm.get("tags"))]:
            continue
        fehlend = fehlende_pflichtteile(fm, body)
        if ist_thema(fm) and thema_altformat(body):
            thema_alt.append(rel(p))
        if fehlend:
            teile.append(f"{rel(p)} ({fm.get('form') or fm.get('type') or 'thema'}): fehlt {', '.join(fehlend)}")
    section(out, "3b. Pflichtteile", teile, "alle vorhanden")
    if thema_alt:
        out.append(f"3b2. Info: {len(thema_alt)} Themen-Notizen im Altformat (altes Fragenpaar)")

    rueck = [p for p, (fm, body, _) in data.items() if ohne_beispiel(fm, body)]
    if rueck:
        out.append(f"3o. Info: Rückstand Beispielregel: {len(rueck)} Notizen ohne Beispiel; "
                   "Nachzug über `fix heile` (ops/GESUNDHEIT.md)")
    else:
        out.append("3o. Beispielregel: ✓ jede Notiz im neuen Format hat ein Beispiel")

    # 3p Themen-Notizen ohne Link auf ein anderes Thema (Info; Verbindungen nach außen → themen.md)
    themen_namen = {nfc(p.stem) for p, (fm, _, _) in data.items() if ist_thema(fm)}
    ohne_aussen = sorted(nfc(p.stem) for p, (fm, body, _) in data.items() if ist_thema(fm)
                         and not ({nfc(link_target(x)) for x in find_wikilinks(strip_code(body))} & (themen_namen - {nfc(p.stem)})))
    if ohne_aussen:
        out.treffer["3p"] = ohne_aussen
        out.append(f"3p. Info: {len(ohne_aussen)} von {len(themen_namen)} Themen-Notizen verlinken kein anderes Thema; "
                   "Verbindungen nach außen prüft der Ingest (4i) bei Berührung, ein gezielter Nachzug läuft über `fix`")

    # 3c Einleitung
    r2 = []
    for p, (fm, body, _) in data.items():
        if fm.get("type") not in ("konzept", "prozedur"):
            continue
        k = kernidee(body)
        if not k:
            continue
        n = len(saetze(k))
        if n > 5:
            r2.append(f"{rel(p)}: {n} Sätze")
        if FORMEL_RE.search(k):
            r2.append(f"{rel(p)}: Formel in der Einleitung")
    section(out, "3c. Einleitung von Konzept und Prozedur (höchstens 5 Sätze, keine Formel)", r2, "eingehalten")

    # 3d Lesbarkeit: sehr lange Absätze (Hinweis, Urteil bei lint). Wortgetreue Definitionen, Listen,
    # Tabellen und Code zählen nicht.
    lang = []
    for p, (_, body, _) in data.items():
        skip, treffer = False, []
        for line in FENCE_RE.sub("", body).splitlines():
            s = line.strip()
            if s.startswith("#"):
                skip = bool(WORTGETREU_RE.match(s))
                continue
            if skip or not s or s.startswith(("|", ">", "---", "$$", "- ", "* ", "**Definition",
                                              "**Voraussetzung", "**Aussage")) or re.match(r"\d+\.\s", s):
                continue
            if len(s) > LANG_ABSATZ:
                treffer.append(s)
        if treffer:
            lang.append(f"{rel(p)}: {len(treffer)} Absatz/Absätze über {LANG_ABSATZ} Zeichen, "
                        f"z. B. „{treffer[0][:70]}…“")
    section(out, "3d. Lesbarkeit: sehr lange Absätze (Hinweis)", lang, "keine")

    # 3n Zusammenhänge als Link statt als Satz (Hinweis; im Altbestand häufig, Auszug)
    nackt = []
    for p, (_, body, _) in data.items():
        text = FENCE_RE.sub("", body)
        a, b = len(NACKT_RE.findall(text)), len(KLAMMERLINK_RE.findall(text))
        c = len(SIEHE_RE.findall(text))
        if a or b or c:
            nackt.append(f"{rel(p)}: {a} Gehört-zu- oder Siehe-Zeile(n), {b} Link(s) in Klammern hinter dem Satz, "
                         f"{c} „siehe [[…]]“ oder „→ [[…]]“ im Satz")
    if nackt:
        out.treffer["3n"] = nackt
        out.append(f"3n. Zusammenhänge als Link statt als Satz, Link nicht im Satz (Hinweis) ({len(nackt)} Notizen, "
                   f"die ersten {min(len(nackt), 10)}):\n    - " + "\n    - ".join(nackt[:10]))
    else:
        out.append("3n. Zusammenhänge als Link statt als Satz, Link nicht im Satz: ✓ keine")

    # 3e Namen und Aliase: innerhalb eines Fachs eindeutig, über Fächer dürfen sich Aliase überlappen
    owners: dict[tuple, list[str]] = {}
    for p, (fm, _, _) in data.items():
        for name in [p.stem] + [str(a) for a in as_list(fm.get("aliases"))]:
            owners.setdefault((str(fm.get("fach") or ""), key(name)), []).append(nfc(p.stem))
    kollision = [f"„{k[1]}“ bei {', '.join(sorted(set(v)))}" for k, v in sorted(owners.items())
                 if len(set(v)) > 1]
    # Homonyme: Klammerzusatz = Anzeigename des Fachs; ein Begriff mit und ohne Zusatz ist unvollständig
    zusatz_re = re.compile(r"^(.*) \(([^()]+)\)$")
    anzeige = {v: k for k, v in faecher_map.items()}
    gruppen: dict[str, list[tuple[str, str | None]]] = {}
    for p, (fm, _, _) in data.items():
        m = zusatz_re.match(nfc(p.stem))
        if m and m.group(2) in anzeige:
            gruppen.setdefault(key(m.group(1)), []).append((nfc(p.stem), m.group(2)))
            if fm.get("fach") and anzeige[m.group(2)] != str(fm.get("fach")):
                kollision.append(f"{nfc(p.stem)}: Klammerzusatz passt nicht zu fach {fm.get('fach')}")
        else:
            gruppen.setdefault(key(p.stem), []).append((nfc(p.stem), None))
    for k, v in sorted(gruppen.items()):
        if any(x[1] for x in v) and any(not x[1] for x in v):
            kollision.append("Homonym ohne Klammerzusatz bei " + ", ".join(x[0] for x in v if not x[1])
                             + " (daneben " + ", ".join(x[0] for x in v if x[1]) + ")")
    bad = [rel(p) for p in notes if re.search(r'[\\/:*?"<>|#^\[\]]', p.stem)]
    section(out, "3e. Namens- und Alias-Kollisionen", kollision, "keine")
    section(out, "3f. Unzulässige Zeichen im Dateinamen", bad, "keine")

    # 3h Links aus notes/
    tot = []
    note_keys = {key(p.stem) for p in notes}
    for p, (_, _, text) in data.items():
        for t in find_wikilinks(text):
            st = resolve(t, idx)
            if st == "dead":
                tot.append(f"{rel(p)} → [[{t}]]")
            elif st == "ambiguous":
                tot.append(f"{rel(p)} → [[{t}]] (mehrdeutig)")
    section(out, "3h. Tote oder mehrdeutige Links", tot, "alle lösen auf")

    # 3j Thema-Zugehörigkeit: thema existiert, ist Themen-Notiz, gleiches fach, keine Kreise
    by_key = {key(p.stem): p for p in notes}
    thema_issues = []
    for p, (fm, _, _) in data.items():
        for t in as_list(fm.get("thema")):
            name = link_target(t)
            tp = by_key.get(key(name))
            if not tp:
                thema_issues.append(f"{rel(p)}: thema [[{name}]] existiert nicht")
            elif not ist_thema(data[tp][0]):
                thema_issues.append(f"{rel(p)}: thema [[{name}]] ist keine Themen-Notiz")
            else:
                f1, f2 = fm.get("fach"), data[tp][0].get("fach")
                if f1 and f2 and f1 != f2:
                    thema_issues.append(f"{rel(p)}: fach {f1} passt nicht zu fach {f2} von [[{name}]]")
        if ist_thema(fm):
            seen, cur = [key(p.stem)], p
            while True:
                ts = as_list(data[cur][0].get("thema"))
                nxt = by_key.get(key(link_target(ts[0]))) if ts else None
                if not nxt or not ist_thema(data[nxt][0]):
                    break
                if key(nxt.stem) in seen:
                    thema_issues.append(f"{rel(p)}: Kreis in der thema-Kette ({' → '.join(seen)} → {key(nxt.stem)})")
                    break
                seen.append(key(nxt.stem))
                cur = nxt
    section(out, "3j. Themen-Zugehörigkeit", thema_issues, "jede Notiz liegt in einem Thema desselben Fachs, keine Kreise")

    # 3k Waisen: keine eingehenden Links aus anderen Notizen
    incoming = {key(p.stem): 0 for p in notes}
    for p, (_, _, text) in data.items():
        for t in set(key(x) for x in find_wikilinks(text)):
            if t in incoming and t != key(p.stem):
                incoming[t] += 1
    section(out, "3k. Waisen (kein eingehender Link und kein thema)",
            [rel(p) for p in notes if incoming[key(p.stem)] == 0
             and not (as_list(data[p][0].get("thema")) and not ist_thema(data[p][0]))], "keine")

    # 3l Stubs
    stubs = [rel(p) for p, (fm, _, _) in data.items() if "stub" in [str(t) for t in as_list(fm.get("tags"))]]
    section(out, "3l. Info: Stubs", stubs, "keine")

    typen = {}
    for fm, _, _ in data.values():
        t = fm.get("type") or "ohne type"
        typen[t] = typen.get(t, 0) + 1
    out.append("3m. Info: " + ", ".join(f"{v} {k}" for k, v in sorted(typen.items())))
    formen = {}
    for fm, _, _ in data.values():
        if fm.get("form"):
            formen[fm["form"]] = formen.get(fm["form"], 0) + 1
    if formen:
        out.append("3m2. Info: " + ", ".join(f"{v} {k}" for k, v in sorted(formen.items())))
    return out


# ---------------------------------------------------------------- Bereich 4: Ingest
#
# Hinweise für einen Ingest, der ohne Bestätigung des Nutzers läuft. Sie ersetzen kein Urteil:
# Sie zeigen dem Schreiber und dem Gegenleser, wo sie hinsehen sollen. Geprüft werden nur die
# Notizen, die die genannte Quelle in `quelle` tragen, und der Stand gegenüber dem letzten Commit.

VERBINDUNG_MAX = 6   # Hinweise 4i je Ingest (Obergrenze fremder Themen-Notizen, die der Ingest nachzieht: 3)
LISTE_MAX, ALIAS_MAX, PUNKT_LANG = 7, 5, 220   # Listenzeilen je Abschnitt, Aliase je Notiz: darüber meldet 4h (Hinweis)
KURZ, LANG = 700, 8000   # Zeichen im Text einer Notiz ohne Frontmatter (Bestand 2026-11: 782 bis 7622)
CLUSTER_MIN = 5          # Notizen je Themen-Notiz, darunter bleiben sie im verwandten Thema (themen.md); keine Obergrenze
DECKUNG_MIN = 0.75       # Anteil der Wörter einer Definition, die in der Quelle stehen müssen
ENTFERNT_MIN = 5         # ab so vielen entfernten oder geänderten Zeilen wird eine Notiz gemeldet
DEFINITION_RE = re.compile(r"\*\*Definition([^*\n]*)\*\*[ \t]*(.*?)(?=\n\s*\n|\n\*\*|\Z)", re.S)
# Definitionen und Satzaussagen einschließlich ihrer Voraussetzungen stehen wortgetreu in Abschnitten.
ABSCHNITT_RE = re.compile(r"^#{2,4}\s+(?:Definition|Aussage|Voraussetzung und Aussage|Voraussetzung)\b([^\n]*)\n+(.*?)(?=\n#{1,6}\s|\Z)", re.M | re.S)
WORT_RE = re.compile(r"[a-zäöüß0-9]+")
ENDUNGEN = ("en", "er", "es", "e", "n", "s")
_QUELLTEXT: dict = {}


def woerter(text: str) -> list[str]:
    """Wörter in Kleinschreibung. NFKC löst Ligaturen (ﬁ) und zerlegte Umlaute aus PDFs auf,
    Trennstriche am Zeilenende werden zusammengezogen."""
    t = unicodedata.normalize("NFKC", text)
    t = re.sub(r"(\w)-[ \t]*\n\s*(\w)", r"\1\2", t)
    return WORT_RE.findall(t.lower())


def quelltext(datei: str):
    """Wörter einer Quelle: .md direkt, .pdf über pdftotext. None, wenn kein Text lesbar ist."""
    if datei in _QUELLTEXT:
        return _QUELLTEXT[datei]
    pfad, text = ROOT / datei, None
    if pfad.suffix == ".md" and pfad.exists():
        text = read(pfad)
    elif pfad.suffix == ".pdf" and pfad.exists() and shutil.which("pdftotext"):
        try:
            r = subprocess.run(["pdftotext", "-enc", "UTF-8", str(pfad), "-"],
                               capture_output=True, timeout=180)
            text = r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None
        except (OSError, subprocess.TimeoutExpired):
            text = None
    _QUELLTEXT[datei] = woerter(text) if text is not None else None
    return _QUELLTEXT[datei]


def englisch(tokens: list[str]) -> bool:
    """Notizen sind deutsch. Aus einer englischen Quelle sind Definitionen übersetzt,
    ein Wortlautvergleich wäre dort immer ein Fehlbefund."""
    z = {w: 0 for w in ("the", "and", "of", "is", "der", "die", "und", "ist")}
    for w in tokens:
        if w in z:
            z[w] += 1
    return z["the"] + z["and"] + z["of"] + z["is"] > z["der"] + z["die"] + z["und"] + z["ist"]


def definitionen(body: str) -> list[tuple[str, str]]:
    """(Beschriftung, Text) je Definition, als beschriftete Zeile oder als Abschnitt. Die Beschriftung
    nennt bei mehreren Quellen die Datei."""
    out = []
    for label, text in DEFINITION_RE.findall(body) + ABSCHNITT_RE.findall(abschnitte(body)):
        text = re.sub(r"\[\[(?:[^\]|]*\\?\|)?([^\]]*)\]\]", r"\1", text)  # [[A|b]] → b, [[A]] → A
        text = text.replace("[Ergänzung]", " ")
        # Formeln und Code stehen im PDF-Text anders als in LaTeX, verglichen wird nur die Prosa
        text = INLINE_CODE_RE.sub(" ", MATH_RE.sub(" ", re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)))
        out.append((label, text))
    return out


def deckung(defn: list[str], quelle: list[str], joined: str) -> float:
    """1.0 bei wörtlichem Fund, sonst der Anteil der Inhaltswörter (ab 4 Zeichen), die in der Quelle stehen."""
    if not defn:
        return 1.0
    if " " + " ".join(defn) + " " in joined:
        return 1.0
    inhalt = [w for w in defn if len(w) >= 4] or defn
    menge = set(quelle)
    return sum(1 for w in inhalt if w in menge) / len(inhalt)


def stamm(name: str) -> str:
    """Grober Wortstamm für den Namensvergleich, ohne Leerzeichen und Bindestriche:
    „Normalformen“ und „Normalform“ fallen zusammen, ebenso „Software-Projektmanagement“
    und „Softwareprojektmanagement“. Gegensätze (Überwachtes und Unüberwachtes Lernen) nicht."""
    teile = []
    for w in woerter(name):
        for e in ENDUNGEN:
            if w.endswith(e) and len(w) - len(e) >= 4:
                w = w[: -len(e)]
                break
        teile.append(w)
    return "".join(teile)


def git(*args: str):
    """Ausgabe eines git-Befehls im Vault, None ohne Repository oder bei einem Fehler."""
    try:
        r = subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=ROOT,
                           capture_output=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None


def git_stand() -> tuple:
    """(neu, geändert, gelöscht, {Notiz: (dazu, weg)}) für notes/ gegenüber dem letzten Commit.
    Vier None, wenn git nicht antwortet."""
    status = git("status", "--porcelain", "-z", "--", "notes")
    zahlen = git("diff", "--numstat", "--no-renames", "-z", "HEAD", "--", "notes")
    if status is None or zahlen is None:
        return None, None, None, None
    neu, geaendert, geloescht = set(), set(), set()
    for eintrag in status.split("\0"):
        if len(eintrag) < 4:
            continue
        code, name = eintrag[:2], nfc(Path(eintrag[3:]).stem)
        if "?" in code or "A" in code:
            neu.add(name)
        elif "D" in code:
            geloescht.add(name)
        else:
            geaendert.add(name)
    zeilen = {}
    for eintrag in zahlen.split("\0"):
        teile = eintrag.split("\t")
        if len(teile) == 3 and teile[0].isdigit() and teile[1].isdigit():
            zeilen[nfc(Path(teile[2]).stem)] = (int(teile[0]), int(teile[1]))
    return neu, geaendert, geloescht, zeilen


def check_ingest(notes: list[Path], quellen: list[str]) -> list[str]:
    out = []
    ziele = {nfc(Path(q).name) for q in quellen}
    fehlt = sorted(z for z in ziele if not (RAW / z).exists()
                   and not any(nfc(p.name) == z for p in gather_raw()))
    if fehlt:
        out.append("4. Quelle nicht in raw/ gefunden: " + ", ".join(fehlt))

    data = {}
    for p in notes:
        text = read(p)
        fm = parse_frontmatter(text)
        _, body = split_frontmatter(text)
        dateien = []
        for q in as_list(fm.get("quelle")):
            d = q.get("datei") if isinstance(q, dict) else q
            if d:
                dateien.append(nfc(str(d)))
        data[p] = (fm, body, dateien)
    eigene = [p for p in notes if any(Path(d).name in ziele for d in data[p][2])]
    eigene_namen = {nfc(p.stem) for p in eigene}

    # 4a Notizen dieses Ingests
    neu, geaendert, geloescht, zeilen = git_stand()
    if neu is None:
        out.append("4a. Info: git antwortet nicht, neu und ergänzt lassen sich nicht unterscheiden; "
                   f"{len(eigene)} Notizen tragen die Quelle: " + ", ".join(sorted(eigene_namen)))
    else:
        out.append(f"4a. Info: {len(eigene)} Notizen tragen die Quelle (Stand gegenüber dem letzten Commit)")
        for label, menge in (("neu", eigene_namen & neu), ("ergänzt", eigene_namen & geaendert),
                             ("unverändert", eigene_namen - neu - geaendert)):
            if menge:
                out.append(f"    - {label} ({len(menge)}): " + ", ".join(sorted(menge)))
        fremd = (neu | geaendert) - eigene_namen
        if fremd:
            out.append(f"    - geändert ohne diese Quelle ({len(fremd)}, Rückrichtung oder andere Arbeit): "
                       + ", ".join(sorted(fremd)))

    # 4b Herkunft: Definitionen im Wortlaut der Quelle
    r4, info = [], []
    for p in eigene:
        fm, body, dateien = data[p]
        for label, text in definitionen(body):
            # Nennt die Beschriftung keine Datei, kann die Definition aus jeder Quelle der Notiz
            # stammen: Sie gilt als belegt, wenn eine davon sie trägt.
            genannt = re.search(r"raw/[^,)]+", label)
            kandidaten = [nfc(genannt.group(0).strip())] if genannt else dateien
            if genannt and Path(kandidaten[0]).name not in ziele:
                continue  # Definition stammt ausdrücklich aus einer anderen Quelle
            defn = woerter(text)
            if sum(1 for w in defn if len(w) >= 4) < 4:
                continue  # fast nur Formel, kein Wortlaut zum Vergleichen
            beste, lesbar, offen = 0.0, False, False
            for d in kandidaten:
                tokens = quelltext(d)
                if tokens is None or len(tokens) < 200:
                    offen = True
                    if Path(d).name in ziele:
                        info.append(f"{Path(d).name}: kein Text lesbar (Scan oder pdftotext fehlt)")
                    continue
                if englisch(tokens):
                    offen = True
                    if Path(d).name in ziele:
                        info.append(f"{Path(d).name}: englische Quelle, Definitionen sind übersetzt")
                    continue
                lesbar = True
                beste = max(beste, deckung(defn, tokens, " " + " ".join(tokens) + " "))
            if lesbar and not offen and beste < DECKUNG_MIN:
                kurz = " ".join(text.split())[:80]
                r4.append(f"{rel(p)}: {round(beste * 100)} % der Wörter in der Quelle, „{kurz}…“")
    section(out, "4b. Herkunft: Definition weicht vom Wortlaut der Quelle ab (Hinweis)", r4, "keine Abweichung")
    for zeile in sorted(set(info)):
        out.append(f"    Info: {zeile}, Wortlaut nicht geprüft")


    # 4c Zuschnitt-Signale
    r9 = []
    for p in eigene:
        fm, body, _ = data[p]
        tags = [str(t) for t in as_list(fm.get("tags"))]
        if ist_thema(fm) or "stub" in tags:
            continue
        n = len(body.strip())
        if n < KURZ and fm.get("form") not in ("begriff", "notation", "regelwerk"):
            r9.append(f"{rel(p)}: {n} Zeichen, trägt eine Stufe aus klassifikation-schneiden.md (1a) eine eigene Notiz "
                      "oder ist es ein Abschnitt?")
        elif n > LANG:
            r9.append(f"{rel(p)}: {n} Zeichen, steckt mehr als eine Hauptform in der Notiz?")
    themen = {key(link_target(t)) for p in eigene for t in as_list(data[p][0].get("thema"))
              if not ist_thema(data[p][0])}
    for t in sorted(themen):
        n = sum(1 for fm, _, _ in data.values() if not ist_thema(fm)
                and t in {key(link_target(x)) for x in as_list(fm.get("thema"))})
        if n < CLUSTER_MIN:
            r9.append(f"Thema „{t}“: {n} Notizen, weniger als {CLUSTER_MIN}: zu einem verwandten Thema zusammenlegen?")
    section(out, "4c. Zuschnitt-Signale (Hinweis)", r9, "keine")

    # 4f Links in Klammern hinter dem Satz und „Gehört zu“-Zeilen in Notizen im neuen Format (Befund bei Migration)
    r10 = []
    for p in eigene:
        fm, body, _ = data[p]
        if not fm.get("form"):
            continue
        text = FENCE_RE.sub("", body)
        a, b = len(NACKT_RE.findall(text)), len(KLAMMERLINK_RE.findall(text))
        c = len(SIEHE_RE.findall(text))
        if a or b or c:
            r10.append(f"{rel(p)}: {a} Gehört-zu- oder Siehe-Zeile(n), {b} Link(s) in Klammern hinter dem Satz, "
                       f"{c} „siehe [[…]]“ oder „→ [[…]]“ im Satz")
    section(out, "4f. Links in Klammern, „siehe“ im Satz und Gehört-zu-Zeilen in Notizen mit form (muss behoben werden)", r10, "keine")

    # 4g Gerüst-Feinheiten in Notizen mit form (Befund): Einleitung von drei bis fünf Sätzen, Abschnitte bei satz
    r11 = []
    for p in eigene:
        fm, body, _ = data[p]
        if not fm.get("form"):
            continue
        if fm.get("type") in ("konzept", "prozedur"):
            k = kernidee(body)
            if k and len(saetze(k)) < 3:
                r11.append(f"{rel(p)}: Einleitung hat {len(saetze(k))} Satz/Sätze, verlangt sind drei bis fünf")
        if fm.get("form") == "satz":
            fehlt = [x for x in ("## Voraussetzung", "## Aussage") if not teil_vorhanden(x, body)]
            if fehlt:
                r11.append(f"{rel(p)}: satz ohne {' und '.join(fehlt)}")
    section(out, "4g. Gerüst: Einleitung unter drei Sätzen, satz ohne Voraussetzung/Aussage (muss behoben werden)", r11, "keine")

    # 4h Listen und Aliase in Notizen mit form (Hinweis): Abschnitte sind der Normalfall
    r12 = []
    for p in eigene:
        fm, body, _ = data[p]
        if not fm.get("form") or ist_thema(fm):
            continue
        text = FENCE_RE.sub("", body)
        for teil in re.split(r"^(?=#{2,4} )", text, flags=re.M):
            kopf = teil.split("\n", 1)[0].strip("# ").strip()
            if kopf.startswith(("Zusammenh", "Beispiel", "Beweis", "Vorgehen", "Schritt", "Voraussetzung")):
                continue  # Verzeichnisse, Rechnungen und Schritte sind Listen
            punkte = re.findall(r"^\s*[-*]\s.*$", teil, re.M)
            n, lang = len(punkte), sum(1 for x in punkte if len(x) > PUNKT_LANG)
            if n > LISTE_MAX or lang >= 2:
                r12.append(f"{rel(p)}: Abschnitt „{kopf or 'Einleitung'}“ hat {n} Listenzeilen, davon {lang} länger als "
                           f"{PUNKT_LANG} Zeichen (höchstens {LISTE_MAX}, lange Punkte sind Abschnitte): "
                           "als Unterabschnitte schreiben, Sätze auslagern?")
        al = len(as_list(fm.get("aliases")))
        if al > ALIAS_MAX:
            r12.append(f"{rel(p)}: {al} Aliase, höchstens {ALIAS_MAX}: trägt die Notiz mehrere Begriffe?")
    section(out, "4h. Listen und Aliase: Abschnitte sind der Normalfall (Hinweis)", r12, "keine")

    # 4d Namen: gleicher Wortstamm in verschiedenen Notizen. Themen-Notizen sind ausgenommen:
    # Ein Fakt „Reihe“ neben dem Thema „Reihen“ ist gewollt.
    namen = []  # (Vergleichsschlüssel, Stamm, Name, Notiz)
    for p in notes:
        if ist_thema(data[p][0]):
            continue
        for name in [p.stem] + [str(a) for a in as_list(data[p][0].get("aliases"))]:
            namen.append((key(name), stamm(name), nfc(name), nfc(p.stem)))
    drift = set()
    for k1, s1, n1, besitzer1 in namen:
        if besitzer1 not in eigene_namen or len(s1) < 4:  # „T(n)“ und „TN“ sind kein Namens-Drift
            continue
        for k2, s2, n2, besitzer2 in namen:
            if besitzer1 == besitzer2 or k1 == k2:  # gleiche Schreibweise meldet schon 3e
                continue
            if s1 == s2:
                paar = sorted([f"„{n1}“ ({besitzer1})", f"„{n2}“ ({besitzer2})"])
                drift.add(" ↔ ".join(paar))
    section(out, "4d. Namen: Gleicher Wortstamm in verschiedenen Notizen (Hinweis)", sorted(drift), "keine")

    # 4e Bestandsschutz
    if neu is not None:
        schutz = [f"notes/{n}.md: gelöscht" for n in sorted(geloescht)]
        for name, (dazu, weg) in sorted(zeilen.items()):
            if weg >= ENTFERNT_MIN and name not in geloescht:
                schutz.append(f"notes/{name}.md: {weg} Zeilen entfernt oder geändert, {dazu} neu")
        section(out, "4e. Bestandsschutz: bestehende Notizen seit dem letzten Commit (Hinweis)",
                schutz, "nichts gelöscht, keine größeren Eingriffe")

    # 4i Verbindungen nach außen: Links der Notizen dieser Quelle zu Notizen anderer Themen, die die Themen-Notiz
    # (oder die des anderen Themas) nicht aufgreift. Findet nur, was schon verlinkt ist (→ themen.md).
    stems = {nfc(p.stem): p for p in notes}
    def thema_von(p):
        t = as_list(data[p][0].get("thema"))
        return nfc(link_target(t[0])) if t else ""
    def kette(t):
        oben, n = set(), 0
        while t and t not in oben and n < 20:
            oben.add(t)
            tp = stems.get(t)
            t = thema_von(tp) if tp else ""
            n += 1
        return oben
    def themenlinks(p):
        return {nfc(link_target(x)) for x in find_wikilinks(strip_code(data[p][1]))}
    def mein_thema(p):
        return nfc(p.stem) if ist_thema(data[p][0]) else thema_von(p)
    fach_von = {nfc(p.stem): data[p][0].get("fach", "") for p in notes}
    rein = {}  # (Thema T, Thema U) -> Beispiele
    for p in eigene:
        if ist_thema(data[p][0]):
            continue
        t = mein_thema(p)
        if not t:
            continue
        for ziel in themenlinks(p):
            zp = stems.get(ziel)
            if zp is None or ist_thema(data[zp][0]):
                continue
            u = thema_von(zp)
            if u and u != t and u not in kette(t) and t not in kette(u):
                rein.setdefault((t, u), set()).add(f"{nfc(p.stem)} → {ziel}")
    for q in notes:   # Notizen anderer Themen, die auf Notizen dieser Quelle verlinken
        if ist_thema(data[q][0]) or q in eigene:
            continue
        u = thema_von(q)
        for ziel in themenlinks(q) & eigene_namen:
            zp = stems.get(ziel)
            t = thema_von(zp) if zp else ""
            if t and u and u != t and u not in kette(t) and t not in kette(u):
                rein.setdefault((t, u), set()).add(f"{nfc(q.stem)} → {ziel}")
    hinweise = []
    for (t, u), bsp in sorted(rein.items(), key=lambda kv: (fach_von.get(kv[0][0]) == fach_von.get(kv[0][1]), kv[0])):
        tp, up = stems.get(t), stems.get(u)
        if tp is None or up is None:
            continue
        namen = {t, u} | {x.split(" → ")[0] for x in bsp} | {x.split(" → ")[1] for x in bsp}
        fehlt = []
        if not (themenlinks(tp) & (namen - {t})):
            fehlt.append(f"„{t}“ nennt „{u}“ nicht")
        if not (themenlinks(up) & (namen - {u})):
            fehlt.append(f"„{u}“ nennt „{t}“ nicht")
        if fehlt:
            art = "anderes Fach" if fach_von.get(t) != fach_von.get(u) else "gleiches Fach"
            hinweise.append(f"{t} ↔ {u} ({art}; {'; '.join(fehlt)}); Links z. B. " + ", ".join(sorted(bsp)[:2]))
    hinweise = hinweise[:VERBINDUNG_MAX]
    section(out, f"4i. Verbindungen nach außen: Themen-Notiz erklärt sie nicht (Hinweis, höchstens {VERBINDUNG_MAX}, anderes Fach zuerst)",
            hinweise, "keine offenen Verbindungen zwischen Themen")
    return out


def offene_quellen() -> list[str]:
    """Quellen in raw/, die nicht in INGESTED.md stehen (Name oder Prüfsumme).

    Offen ist auch eine neue Fassung: Name mit Prüfsumme eingetragen, Inhalt inzwischen anders.
    Altbestand ohne Prüfsumme gilt über den Namen als bearbeitet.
    """
    namen, summen, mit_summe = set(), set(), set()
    for line in read(OPS / "INGESTED.md").splitlines():
        if not line.startswith("- "):
            continue
        name, _, rest = line[2:].partition(" | sha256:")
        name = nfc(name.strip())
        if rest.strip():
            summen.add(rest.strip())
            mit_summe.add(name)
        namen.add(re.sub(r"\s*\(Kapitel[^)]*\)$", "", name))
    return [p.name for p in gather_raw()
            if (nfc(p.name) not in namen or nfc(p.name) in mit_summe) and sha256(p) not in summen]


def teilweise_quellen(offen: list[str]) -> list[str]:
    """Quellen mit Kapitelzeilen in INGESTED.md, bei denen noch Kapitel fehlen (außer den schon offenen)."""
    import umfang  # liegt neben diesem Skript in ops/

    marken = umfang.ingested()[1]
    zeilen = []
    for p in gather_raw():
        if p.name in offen or nfc(p.name) not in marken or p.suffix.lower() != ".pdf":
            continue
        stand = umfang.teilstand(p, marken[nfc(p.name)])
        if stand:
            zeilen.append(f"{p.name} — {stand}")
    return zeilen


# ---------------------------------------------------------------- Gesundheit
#
# Sensor und Warteschlange für das selbstheilende System (Skill fix, Skill lint). Schreibt ops/GESUNDHEIT.md
# neu (überschrieben, höchstens MAX_ZEILEN Zeilen). Gewichte und Deckel sind Konstanten und hier änderbar.

GEWICHT = {"altformat": 3.0, "befunde_max": 5, "befunde": 1.0, "alt_monate": 6, "alt": 1.0,
           "links": 1.0, "aktiv": 2.0, "merkliste": 2.0, "vor_formatstand": 2.0, "regelverstoss": 2.0}
DECKEL_INGEST = 3     # Altnotizen, die ein Ingest nachzieht (Regel „Mitmigrieren“ in ingest/SKILL.md)
DECKEL_LAUF = 5       # Notizen je Aufruf von `fix heile` (Standard)
QUEUE_LAENGE = 30     # Zeilen der Warteschlange in GESUNDHEIT.md
MAX_ZEILEN = 110


AKTIV_TAGE = 30                     # Fenster vor dem neuesten Ingest


def kuerzel(name: str) -> str:
    """Modulkürzel aus einem Dateinamen: „DSA Vorlesung-07 …“ → DSA, „MODS2627 …“ → MODS, „M3 Vorlesung Skript“ → M3.
    Markdown-Exporte und Namen ohne Kürzel: „ohne Modul“."""
    name = Path(name).name
    erst = re.sub(r"2627$", "", name.split(" ", 1)[0])
    if re.fullmatch(r"[A-Z][A-Z0-9]*", erst) and not name.endswith(".md"):
        return erst
    return "ohne Modul"


def aktive_module() -> tuple[list[str], date | None]:
    """Aktiv sind die Module, aus denen in den letzten AKTIV_TAGE Tagen vor dem neuesten Ingest eine Quelle
    ingestiert wurde (LOG-Tags ingest und ingest-batch, nicht migration). Zählt vom neuesten Ingest, nicht von
    heute: Eine Ferienpause ändert nichts."""
    tag, je = None, {}
    for z in read(OPS / "LOG.md").splitlines():
        if z.startswith("## "):
            try:
                tag = date.fromisoformat(z[3:].strip())
            except ValueError:
                tag = None
        m = re.match(r"- \*\*ingest(?:-batch)?\*\*\s+`([^`]+)`", z)
        if m and tag:
            k = kuerzel(m.group(1))
            if k != "ohne Modul":
                je[k] = max(je.get(k, date.min), tag)
    if not je:
        return [], None
    neuester = max(je.values())
    return sorted(k for k, d in je.items() if d >= neuester - timedelta(days=AKTIV_TAGE)), neuester


def formatstand() -> tuple[date, list[str]]:
    text = read(OPS / "formatstand.md")
    m = re.search(r"Letzte Regeländerung:\s*(\d{4}-\d{2}-\d{2})", text)
    return (date.fromisoformat(m.group(1)) if m else date.min), aktive_module()[0]


def modul_von(datei: str) -> str:
    return kuerzel(datei)


def als_datum(v) -> date:
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    try:
        return date.fromisoformat(str(v)[:10])
    except ValueError:
        return date.min


def merkliste_alt() -> list[str]:
    """Die Merkliste wird von Hand oder von query geführt und bleibt beim Neuschreiben erhalten."""
    text = read(OPS / "GESUNDHEIT.md")
    m = re.search(r"^## Merkliste[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return [z for z in (m.group(1).splitlines() if m else []) if z.startswith("- [[")]


def gesundheit() -> str:
    notes = gather_notes()
    idx = link_index(notes)
    stand, aktiv = formatstand()
    heute = date.today()
    merk = merkliste_alt()
    gemerkt = {key(t) for z in merk for t in find_wikilinks(z)}
    raw_namen = {nfc(p.name) for p in gather_raw()}
    data = {}
    for p in notes:
        text = read(p)
        fm = parse_frontmatter(text)
        _, body = split_frontmatter(text)
        data[p] = (fm, body, text)
    eingehend = {key(p.stem): 0 for p in notes}
    for p, (_, _, text) in data.items():
        for t in set(key(x) for x in find_wikilinks(text)):
            if t in eingehend and t != key(p.stem):
                eingehend[t] += 1

    bereiche = {"Frontmatter": 0, "Pflichtteile": 0, "Einleitung": 0, "lange Absätze": 0,
                "Link-Form (3n)": 0, "tote Links": 0, "ohne Beispiel": 0}
    zeilen = []   # (Dringlichkeit, Name, Thema, Modul, Gründe)
    rueckfrage = []   # (Name, Modul, Grund)
    alt_je_modul: dict[str, list[int]] = {}
    for p, (fm, body, text) in data.items():
        typ, form = fm.get("type"), fm.get("form")
        thema_alt = ist_thema(fm) and thema_altformat(body)
        alt = (typ in FORMEN and not form) or thema_alt
        quellen = [nfc(str((q.get("datei") if isinstance(q, dict) else q) or "")) for q in as_list(fm.get("quelle"))]
        modul = modul_von(quellen[0]) if quellen else "ohne Modul"
        je = alt_je_modul.setdefault(modul, [0, 0])
        je[1] += 1
        je[0] += 1 if alt else 0

        befunde = []
        if fm.get("__fehler__") or not fm or fm_fehlt(fm):
            befunde.append("Frontmatter"); bereiche["Frontmatter"] += 1
        stub = "stub" in [str(t) for t in as_list(fm.get("tags"))]
        if not stub and fehlende_pflichtteile(fm, body):
            befunde.append("Pflichtteile"); bereiche["Pflichtteile"] += 1
        if typ in ("konzept", "prozedur"):
            k = kernidee(body)
            if k and (len(saetze(k)) > 5 or FORMEL_RE.search(k)):
                befunde.append("Einleitung"); bereiche["Einleitung"] += 1
        if any(len(z.strip()) > LANG_ABSATZ for z in FENCE_RE.sub("", body).splitlines()
               if z.strip() and not z.strip().startswith(("|", ">", "$$", "- ", "* ", "#", "**Definition"))):
            befunde.append("lange Absätze"); bereiche["lange Absätze"] += 1
        b = FENCE_RE.sub("", body)
        if NACKT_RE.search(b) or KLAMMERLINK_RE.search(b) or SIEHE_RE.search(b):
            befunde.append("Link-Form"); bereiche["Link-Form (3n)"] += 1
        if any(resolve(t, idx) != "ok" for t in find_wikilinks(text)):
            befunde.append("tote Links"); bereiche["tote Links"] += 1
        fehlt_bsp = ohne_beispiel(fm, body)
        if fehlt_bsp:
            befunde.append("ohne Beispiel"); bereiche["ohne Beispiel"] += 1

        # In die Warteschlange kommen Altnotizen und Notizen im neuen Format, die gegen die Beispielregel verstoßen
        if not alt and not fehlt_bsp:
            continue
        # Notizen, die sich nicht aus der Quelle nachziehen lassen, kommen nicht in die Warteschlange
        if any(q.startswith("notes/") for q in quellen):
            rueckfrage.append((nfc(p.stem), modul, "Synthese aus Notizen (query), Quellen sind Notizen"))
            continue
        fehlend = [Path(q).name for q in quellen if Path(q).name not in raw_namen]
        if not quellen or fehlend:
            rueckfrage.append((nfc(p.stem), modul, "Quelle fehlt in raw/"))
            continue
        thema = nfc(p.stem) if ist_thema(fm) else nfc(link_target(as_list(fm.get("thema"))[0])) if as_list(fm.get("thema")) else "ohne Thema"
        aktualisiert = als_datum(fm.get("aktualisiert"))
        d = GEWICHT["altformat" if alt else "regelverstoss"] + GEWICHT["befunde"] * min(len(befunde), GEWICHT["befunde_max"])
        gruende = (["Altformat"] if alt else []) + befunde
        if aktualisiert < heute - timedelta(days=30 * GEWICHT["alt_monate"]):
            d += GEWICHT["alt"]; gruende.append("alt")
        d += GEWICHT["links"] * math.log(1 + eingehend.get(key(p.stem), 0))
        if modul in aktiv:
            d += GEWICHT["aktiv"]; gruende.append("aktiv")
        if key(p.stem) in gemerkt:
            d += GEWICHT["merkliste"]; gruende.append("Merkliste")
        if aktualisiert < stand and befunde:
            d += GEWICHT["vor_formatstand"]; gruende.append("vor Formatstand")
        zeilen.append((d, nfc(p.stem), thema, modul, gruende, Path(quellen[0]).name, len(quellen) > 1))

    # nach Quelle gebündelt: ein Lauf von `fix heile` liest nur eine Quelle. Je Quelle die dringendsten
    # DECKEL_LAUF Notizen; die Quellen nach der Summe dieser Werte (viel Dringendes in einer Quelle zuerst).
    je_quelle: dict[str, list] = {}
    for z in sorted(zeilen, key=lambda z: (-z[0], z[1])):
        je_quelle.setdefault(z[5], []).append(z)
    wert = {q: sum(z[0] for z in v[:DECKEL_LAUF]) for q, v in je_quelle.items()}
    bloecke = []   # (Quelle, Wert, Notizen im Block, Altnotizen der Quelle gesamt)
    platz = QUEUE_LAENGE
    for q in sorted(je_quelle, key=lambda q: (-wert[q], q)):
        if platz <= 0:
            break
        block = je_quelle[q][:min(DECKEL_LAUF, platz)]
        bloecke.append((q, wert[q], block, len(je_quelle[q])))
        platz -= len(block)
    rang = [z for b in bloecke for z in b[2]]

    gesamt_alt = sum(a for a, _ in alt_je_modul.values())
    out = [f"# Gesundheit des Wikis", "",
           f"Stand {heute.isoformat()} · Formatstand {stand.isoformat()} · Aktive Module (Ingest der letzten {AKTIV_TAGE} Tage vor "
           f"{aktive_module()[1]}): {', '.join(aktiv) or '–'} · "
           f"Deckel: {DECKEL_INGEST} je Ingest, {DECKEL_LAUF} je Lauf",
           f"Altformat: {gesamt_alt} von {len(notes)} Notizen; in der Warteschlange {len(zeilen)}, "
           f"braucht Rückfrage {len(rueckfrage)}",
           "Je Modul (Altformat/alle): " + ", ".join(f"{m} {a}/{n}" for m, (a, n) in sorted(alt_je_modul.items())
                                                     if a) ,
           "Befunde: " + ", ".join(f"{k} {v}" for k, v in bereiche.items() if v) if any(bereiche.values()) else "Befunde: keine",
           f"Letzte Heilung: {letzte_heilung()}", "",
           f"## Warteschlange (nach Quelle gebündelt, je Quelle höchstens {DECKEL_LAUF}; `fix heile` nimmt den obersten Block)"]
    i = 0
    for q, w, block, gesamt in bloecke:
        out.append(f"### {q} · {w:.1f} · {len(block)} von {gesamt} offenen Notizen dieser Quelle")
        for d, name, thema, modul, gruende, _, mehr in block:
            i += 1
            out.append(f"{i}. [[{name}]] · {d:.1f} · {thema} · {', '.join(gruende)}"
                       + (" · weitere Quellen" if mehr else ""))
    if not rang:
        out.append("(leer)")
    import pflege
    out += ["", *pflege.bericht(data)]
    out += ["", "## Braucht Rückfrage (nicht in der Warteschlange)"]
    gruppen: dict[str, dict[str, list[str]]] = {}
    for name, modul, grund in rueckfrage:
        gruppen.setdefault(grund, {}).setdefault(modul, []).append(name)
    for grund, je in sorted(gruppen.items()):
        anzahl = sum(len(v) for v in je.values())
        mods = ", ".join(f"{m} {len(v)}" for m, v in sorted(je.items(), key=lambda kv: -len(kv[1])))
        beispiel = sorted(n for v in je.values() for n in v)[:2]
        out.append(f"- {grund}: {anzahl} Notizen ({mods}), z. B. " + ", ".join(f"[[{n}]]" for n in beispiel))
    if not rueckfrage:
        out.append("(keine)")
    out += ["", "## Verwaiste Quellen (in INGESTED.md, von keiner Notiz genannt; Löschen nur auf ausdrücklichen Auftrag)"]
    verwaist = verwaiste_quellen(data)
    out += [f"- {n}" for n in verwaist] or ["(keine)"]
    out += ["", "## Merkliste (eine Zeile je Notiz: „- [[Notiz]] — Grund“, bleibt beim Neuschreiben erhalten)"] + merk
    return "\n".join(out) + "\n"


def verwaiste_quellen(data) -> list[str]:
    """Dateien in raw/, die in INGESTED.md stehen und in keiner Notiz unter `quelle` genannt werden.
    Nicht ingestierte Dateien (frisch abgelegte Folien) zählen nie dazu."""
    genannt = set()
    for fm, _, _ in data.values():
        for q in as_list(fm.get("quelle")):
            genannt.add(Path(nfc(str((q.get("datei") if isinstance(q, dict) else q) or ""))).name)
    ingestiert = set()
    for z in read(OPS / "INGESTED.md").splitlines():
        if z.startswith("- "):
            n = nfc(z[2:].partition(" | sha256:")[0].strip())
            ingestiert.add(re.sub(r"\s*\(Kapitel[^)]*\)$", "", n))
    raw = {nfc(p.name) for p in gather_raw()}
    return sorted(n for n in raw if n in ingestiert and Path(n).name not in genannt)


def letzte_heilung() -> str:
    datum, ziel = None, None
    for z in read(OPS / "LOG.md").splitlines():
        if z.startswith("## "):
            datum = z[3:].strip()
        elif re.match(r"- \*\*(migration|fix)\*\*", z):
            ziel = f"{datum} ({re.sub(r'[*`]', '', z[2:].split('→')[0]).strip()})"
    return ziel or "noch keine"


def main() -> None:
    argv = sys.argv[1:]
    if "--offen" in argv:
        offen = offene_quellen()
        teilweise = teilweise_quellen(offen)
        if offen:
            print(f"# Offene Quellen in raw/ ({len(offen)})\n")
            print("\n".join("- " + z for z in offen))
        else:
            print("# Offene Quellen in raw/\n\nKeine: jede Quelle ist mindestens teilweise ingestiert."
                  if teilweise else "# Offene Quellen in raw/\n\nKeine: alle Quellen sind ingestiert.")
        if teilweise:
            print(f"\n# Teilweise ingestiert ({len(teilweise)})\n")
            print("\n".join("- " + z for z in teilweise))
        if offen or teilweise:
            print("\nDer Aufruf: /ingest \"<datei>\" [ohne-review|upgrade]")
        return
    if "--gesundheit" in argv:
        text = gesundheit()
        n = len(text.splitlines())
        (OPS / "GESUNDHEIT.md").write_text(text, encoding="utf-8")
        print(text)
        print(f"→ ops/GESUNDHEIT.md geschrieben ({n} Zeilen)" + ("" if n <= MAX_ZEILEN else f", ACHTUNG über {MAX_ZEILEN}"))
        return
    quellen = [argv[i + 1] for i, a in enumerate(argv) if a == "--ingest" and i + 1 < len(argv)]
    notes = gather_notes()
    print("# ops/check.py — deterministischer Konsistenzbericht\n")
    print("## Bereich 1 — ops/INGESTED.md")
    print("\n".join(check_ingested()))
    print("\n## Bereich 2 — ops/INDEX.md")
    print("\n".join(check_index(notes)))
    print("\n## Bereich 3 — notes/")
    print("\n".join(check_notes(notes)))
    if quellen:
        print("\n## Bereich 4 — Ingest: " + ", ".join(quellen))
        print("\n".join(check_ingest(notes, quellen)))


if __name__ == "__main__":
    main()

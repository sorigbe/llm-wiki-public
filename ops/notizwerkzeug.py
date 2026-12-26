#!/usr/bin/env python3
"""Kleine Hilfen für Ingest und Umstellung (nur Mechanik, kein Inhalt).

Aufruf auf der Kommandozeile (im Vault-Root, mit einem Python, das PyYAML hat):
    /usr/local/bin/python3 ops/notizwerkzeug.py pruefen     # Überschrift-Links ([[Notiz#Abschnitt]]) prüfen
    /usr/local/bin/python3 ops/notizwerkzeug.py zaehlen     # Notizen zählen, INDEX-Kopfzeile setzen
    /usr/local/bin/python3 ops/notizwerkzeug.py log TAG ZIEL TEXT   # LOG-Eintrag anhängen (legt den Datumsblock an)

Aus einem eigenen Skript (immer mit quotiertem Heredoc oder Datei, nie mit ungequotetem <<EOF,
sonst führt die Shell Backticks im Text aus):
    import sys; sys.path.insert(0, "ops")
    from notizwerkzeug import *

Funktionen:
    note(name, thema, quellen, aliases, body, typ, tags)  neue Notiz mit Frontmatter schreiben
    rewrite_body(name, body, quellen, aliases)            Text einer Notiz ersetzen, Frontmatter behalten
    fix({name: [(alt, neu), ...]})                        exakte Textersetzungen, bricht ab, wenn alt fehlt
    relink(M, delete)                                     Links umschreiben (M: alter Titel -> "Neu#Abschnitt"), alte Notizen löschen
    set_section(thema, text) / set_quellen(thema, ...)    Themen-Notiz ab "## Fakten" ersetzen / Quellen setzen
    index_block(thema, block) / drop_index_block(thema)   Abschnitt in ops/INDEX.md setzen / entfernen
    fix_counts()                                          Kopfzeile von ops/INDEX.md aktualisieren
    validate()                                            Überschrift-Links auf nicht vorhandene Ziele (Liste, leer = gut)
    log(tag, ziel, text)                                  Eintrag in ops/LOG.md (Tags laut .claude/rules/ops-log-format.md)

Wichtig:
- Links in Tabellen mit Alias brauchen \\| statt |, sonst bricht die Tabelle in Obsidian.
- Wikilinks nur auf Dateinamen, nicht auf Aliase (Obsidian löst Aliase nicht als Link auf).
- `quelle` ist eine Liste von Dateipfaden ohne Fundstelle. In Frontmatter-Werten kein ": " ohne Anführungszeichen, das ist in YAML ein Fehler.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
N = ROOT / "notes"


def _q(pfad):
    """Pfad für die Liste `quelle`; mit „: “ oder „ #“ muss er in Anführungszeichen stehen."""
    pfad = str(pfad)
    return '"' + pfad.replace('"', '\\"') + '"' if (": " in pfad or " #" in pfad) else pfad


def note(name, thema, quellen, aliases, body, typ="fakt", tags=(), fach=None):
    """Neue Notiz. thema: Titel oder Liste von Titeln der Themen-Notiz(en). quellen: [datei, ...].
    fach: Wert aus ops/faecher.md; ohne Angabe das Fach der (ersten) Themen-Notiz."""
    if fach is None:
        erstes = thema[0] if isinstance(thema, (list, tuple)) else thema
        tf = N / f"{erstes}.md"
        m = re.search(r"^fach:[ \t]*(\S+)", _fm(tf.read_text()), re.M) if tf.is_file() else None
        if not m:
            raise ValueError(f"fach fehlt und ist in der Themen-Notiz {erstes!r} nicht zu finden")
        fach = m.group(1)
    q = "\n".join(f"  - {_q(d)}" for d in quellen)
    al = "\n".join(f"  - {a}" for a in dict.fromkeys(aliases)) if aliases else ""
    al = "\n" + al if al else " []"
    tg = "\n".join(f"  - {t}" for t in tags)
    if isinstance(thema, (list, tuple)):
        th = "\n" + "\n".join(f'  - "[[{t}]]"' for t in thema)
    else:
        th = f' "[[{thema}]]"'
    (N / f"{name}.md").write_text(
        f"---\ntype: {typ}\nfach: {fach}\nthema:{th}\nquelle:\n{q}\naliases:{al}\ntags:{(chr(10) + tg) if tg else ' []'}\n"
        f"erstellt: 2026-11-12\naktualisiert: 2026-11-12\n---\n## {name}\n\n" + body.strip() + "\n"
    )


def _fm(text):
    return text.split("---", 2)[1]


def _fm_quellen(fm):
    m = re.search(r"^quelle:\n(.*?)(?=^aliases:)", fm, re.M | re.S)
    return re.findall(r"  - (.+)", m.group(1))


def rewrite_body(name, body, quellen=None, aliases=None):
    """Text nach dem Titel ersetzen. Optional Quellen (Liste von Dateipfaden) oder Aliase neu setzen."""
    p = N / f"{name}.md"
    fm = _fm(p.read_text())
    if quellen:
        a = fm.index("quelle:\n") + len("quelle:\n")
        b = fm.index("aliases:")
        fm = fm[:a] + "".join(f"  - {_q(d)}\n" for d in quellen) + fm[b:]
    if aliases:
        a = fm.index("aliases:")
        b = fm.index("tags:")
        fm = fm[:a] + "aliases:\n" + "".join(f"  - {x}\n" for x in aliases) + fm[b:]
    p.write_text("---" + fm + "---\n## " + name + "\n\n" + body.strip("\n") + "\n")


def fix(reps):
    for f, rs in reps.items():
        p = N / f"{f}.md"
        s = p.read_text()
        for a, b in rs:
            assert a in s, (f, a[:60])
            s = s.replace(a, b)
        p.write_text(s)


def relink(M, delete):
    """Links auf alte Notizen umschreiben und die alten Notizen löschen.
    M: alter Titel -> 'Neu' oder 'Neu#Abschnitt'. Alter Anzeigetext bleibt als Alias-Text erhalten.
    Auch ops/INDEX.md wird mitgeändert."""
    pat = re.compile(r"\[\[(" + "|".join(map(re.escape, M)) + r")(#[^\]|]*)?(\|[^\]]*)?\]\]")
    dele = {str(N / f"{t}.md") for t in delete}
    n = 0
    for p in list((ROOT / "notes").rglob("*.md")) + [ROOT / "ops/INDEX.md"]:
        if str(p) in dele:
            continue
        s = p.read_text()
        t = pat.sub(lambda x: "[[" + M[x.group(1)] + "|" + (x.group(3)[1:] if x.group(3) else x.group(1)) + "]]", s)
        if t != s:
            p.write_text(t)
            n += 1
    for t in delete:
        f = N / f"{t}.md"
        if f.exists():
            f.unlink()
    return n


def set_section(thema, text):
    p = N / f"{thema}.md"
    s = p.read_text()
    i = s.index("## Fakten") if "## Fakten" in s else s.index("## Konzepte")
    p.write_text(s[:i] + text.strip() + "\n")


def set_quellen(thema, quellen):
    p = N / f"{thema}.md"
    s = p.read_text()
    a = s.index("quelle:\n") + len("quelle:\n")
    b = s.index("aliases:")
    p.write_text(s[:a] + "".join(f"  - {_q(d)}\n" for d in quellen) + s[b:])


def index_block(thema, block):
    p = ROOT / "ops/INDEX.md"
    s = p.read_text()
    h = f"### [[{thema}]]"
    if h in s:
        a = s.index(h)
        cands = [x for x in (s.find("###", a + 5), s.find("\n---\n", a)) if x != -1]
        s = s[:a] + block.strip() + "\n\n" + s[min(cands):].lstrip("\n")
    else:
        s = s.rstrip("\n") + "\n\n" + block.strip() + "\n"
    p.write_text(s)


def drop_index_block(thema):
    p = ROOT / "ops/INDEX.md"
    s = p.read_text()
    h = f"### [[{thema}]]"
    if h not in s:
        return
    a = s.index(h)
    cands = [x for x in (s.find("###", a + 5), s.find("\n---\n", a)) if x != -1]
    p.write_text(s[:a] + s[min(cands):].lstrip("\n"))


def fix_counts():
    p = ROOT / "ops/INDEX.md"
    n = len(list(N.glob("*.md")))
    s = re.sub(r"Notizen in `notes/`: \d+", f"Notizen in `notes/`: {n}", p.read_text(), count=1)
    p.write_text(s)
    return n


def validate():
    """Überschrift-Links ([[Notiz#Abschnitt]]) auf nicht vorhandene Notizen oder Abschnitte."""
    notes = {p.stem: p.read_text() for p in N.glob("*.md")}
    heads = {k: set(re.findall(r"^#{2,4} (.+)$", v, re.M)) for k, v in notes.items()}
    bad = []
    for k, v in notes.items():
        for m in re.finditer(r"\[\[([^\]|#\\]+)#([^\]|\\]+)(?:\\?\|[^\]]*)?\]\]", v):
            t, h = m.group(1), m.group(2)
            if t not in notes or h not in heads[t]:
                bad.append((k, t, h))
    return bad


def log(tag, ziel, text):
    """Eintrag an ops/LOG.md anhängen. Legt den Block `## DATUM` an, wenn der letzte Block nicht von heute ist."""
    from datetime import date
    p = ROOT / "ops/LOG.md"
    s = p.read_text().rstrip("\n")
    kopf = f"## {date.today().isoformat()}"
    ueberschriften = [z for z in s.split("\n") if z.startswith("## ")]
    if not ueberschriften or ueberschriften[-1] != kopf:
        s += f"\n\n{kopf}\n"
    p.write_text(s + f"\n- **{tag}** `{ziel}` → {text}\n")


def _pruefen():
    bad = validate()
    print("Überschrift-Links:", "alle gültig" if not bad else f"{len(bad)} ungültig")
    for k, t, h in bad:
        print(f"  {k} → [[{t}#{h}]]")
    try:
        import yaml  # noqa: F401
    except ImportError:
        print("ACHTUNG: PyYAML fehlt in diesem Python. check.py prüft damit falsch. Anderes Python verwenden (z. B. /usr/local/bin/python3).")
    return 0 if not bad else 1


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "pruefen":
        sys.exit(_pruefen())
    elif cmd == "zaehlen":
        print("Notizen:", fix_counts())
    elif cmd == "log" and len(sys.argv) >= 5:
        log(sys.argv[2], sys.argv[3], " ".join(sys.argv[4:]))
        print("LOG-Eintrag geschrieben.")
    else:
        print(__doc__)

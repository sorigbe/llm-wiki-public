#!/usr/bin/env python3
"""Dossier zu einer Quelle für den Neu-Ingest (ingest, Modus „migration“). Nur lesend, nur Standardbibliothek.

Aufruf (aus jedem Ordner):
    python3 "<Vault>/ops/dossier.py" "raw/<datei>"                      # volle Fassung
    python3 "<Vault>/ops/dossier.py" "raw/<datei>" --kompakt            # eine Zeile je Notiz
    python3 "<Vault>/ops/dossier.py" "raw/<datei>" --notiz "A" --notiz "B"   # volle Fassung nur für diese Notizen

Nennt die Notizen, die die Quelle in `quelle` führen: Altformat (kein form) oder neu, Typ und Form,
Thema, weitere Quellen (Mehrquellen-Notizen), Aliase, zitierte Folien, Gliederung, ausgehende und
eingehende Links und Notizen, die so klein sind, dass sie Abschnitt einer anderen sein könnten.
"""
import collections
import hashlib
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "notes"
WL = re.compile(r"\[\[([^\]|#]+?)(?:#[^\]|]*)?(?:\\?\|[^\]]*)?\]\]")
KLEIN = 1800  # Zeichen: darunter sieht eine Altnotiz nach Unterbegriff aus


def nfc(s):
    return unicodedata.normalize("NFC", s)


def feld(fm, key):
    m = re.search(rf"^{key}:[ \t]*(.*)$", fm, re.M)
    return m.group(1).strip() if m else ""


def liste(fm, key):
    m = re.search(rf"^{key}:[ \t]*\n((?:[ \t]+-[ \t]+.*(?:\n|$))+)", fm + "\n", re.M)
    return re.findall(r"^\s+-\s+(.+)$", m.group(1), re.M) if m else []


def lesen():
    out = {}
    for p in NOTES.glob("*.md"):
        t = p.read_text(encoding="utf8")
        m = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
        if not m:
            continue
        fm, body = m.groups()
        out[nfc(p.stem)] = dict(
            type=("thema" if feld(fm, "ist-thema").lower() == "true" else feld(fm, "type")), form=feld(fm, "form"), thema=feld(fm, "thema"),
            q=liste(fm, "quelle"), aliases=liste(fm, "aliases"), body=body, size=len(t),
            links=sorted({nfc(x.strip()) for x in WL.findall(body)}))
    return out


def main():
    args = sys.argv[1:]
    kompakt, nur = False, []
    rest = []
    i = 0
    while i < len(args):
        if args[i] == "--kompakt":
            kompakt = True
        elif args[i] == "--notiz" and i + 1 < len(args):
            nur.append(nfc(args[i + 1]))
            i += 1
        else:
            rest.append(args[i])
        i += 1
    if len(rest) != 1:
        sys.exit('Aufruf: dossier.py "raw/<datei>" [--kompakt] [--notiz "Name" ...]')
    src = nfc(rest[0])
    pfad = ROOT / src
    if not pfad.exists():
        sys.exit(f"Quelle nicht gefunden: {pfad}")
    notes = lesen()
    inbound = collections.defaultdict(set)
    for n, v in notes.items():
        for l in v["links"]:
            inbound[l].add(n)
    mine = sorted((v | {"name": n} for n, v in notes.items() if src in [nfc(s) for s in v["q"]]),
                  key=lambda v: (v["type"] == "thema", v["name"]))
    sha = hashlib.sha256(pfad.read_bytes()).hexdigest()
    ing = [l.strip() for l in (ROOT / "ops/INGESTED.md").read_text(encoding="utf8").splitlines()
           if sha in l or pfad.name in l]
    alt = lambda v: not v["form"] and v["type"] != "thema"
    print(f"# Dossier: {src}")
    print(f"Größe {pfad.stat().st_size // 1024} KB · sha256 {sha[:12]}… · INGESTED: {ing or 'kein Eintrag'}")
    print(f"Notizen mit dieser Quelle: {len(mine)} (Altformat {sum(1 for v in mine if alt(v))}, "
          f"neu {sum(1 for v in mine if v['form'])}, Themen-Notizen {sum(1 for v in mine if v['type'] == 'thema')})\n")
    folien_alle = set()
    for v in mine:
        status = "THEMA" if v["type"] == "thema" else ("ALT" if alt(v) else "neu")
        folien = sorted({int(x) for x in re.findall(r"Folien?\s+(\d+)", v["body"])})
        folien_alle |= set(folien)
        weitere = [s for s in v["q"] if nfc(s) != src]
        gliederung = re.findall(r"^#{2,4}\s+(.+)$", v["body"], re.M)
        ein = sorted(inbound.get(v["name"], []))
        if nur and v["name"] not in nur:
            continue
        if kompakt and not nur:
            mq = f" · MEHRQUELLEN {len(weitere)}: {', '.join(Path(s).name for s in weitere)}" if weitere else ""
            kl = " · sehr klein" if alt(v) and v["size"] < KLEIN else ""
            print(f"- {v['name']} [{status}] {v['type']}/{v['form'] or '–'} · {v['size']} Z · Thema {v['thema'] or '–'} "
                  f"· {len(v['aliases'])} Aliase · {len([l for l in v['links'] if l in notes])} aus/{len(ein)} ein{mq}{kl}")
            continue
        print(f"## {v['name']} [{status}] {v['type']}/{v['form'] or '–'} · {v['size']} Z · Thema {v['thema'] or '–'}")
        if weitere:
            print(f"   MEHRQUELLEN, weitere Quellen: {weitere}")
        print(f"   Aliase: {v['aliases']}")
        print(f"   Folien zitiert: {folien or 'keine'}")
        print(f"   Gliederung: {' / '.join(gliederung[:12])}")
        print(f"   Verlinkt auf: {[l for l in v['links'] if l in notes][:15]}")
        print(f"   Verlinkt von ({len(ein)}): {ein[:15]}")
        if alt(v) and v["size"] < KLEIN:
            print("   Hinweis: sehr klein, Kandidat für einen Abschnitt in einer Oberbegriff-Notiz")
    print(f"\nZitierte Folien insgesamt: {sorted(folien_alle) or 'keine'}")


if __name__ == "__main__":
    main()

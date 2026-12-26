"""Gezielte Bestandspflege. Ohne --anwenden bleibt das Format unverändert."""
import argparse
from collections import Counter, defaultdict
from datetime import date
import difflib
import hashlib
import json
from pathlib import Path
import re
import tempfile

import check as wiki

STATUS = wiki.OPS / "pruefstand.json"
# Version nur bei einer Änderung der jeweiligen Prüfaufgabe erhöhen.
REGELN = {
    "beweisidee": ("satz", 1),
    "grundidee": ("rechenverfahren", 1),
    "intuition": ("formel", 1),
    "annahmen": ("modell", 1),
    "funktionsweise": ("werkzeug", 1),
    "mentales-modell": ("thema", 1),
    "visualisierung": ("*", 1),
    "verstaendlichkeit": ("*", 1),
}
ZUSTAENDE = ("ausreichend", "verbessert", "befund", "zurueckgestellt")
LABELS = {
    "begriff": ["Definition", "In einfachen Worten", "Abgrenzung", "Verwendung"],
    "formel": ["Formel", "Größen", "Wertebereich", "Interpretation", "Verwendung"],
    "notation": ["Bedeutung", "Abgrenzung", "Verwendung"],
    "werkzeug": ["Wofür", "In einfachen Worten", "Verwendung"],
    "regelwerk": ["Geltungsbereich", "Kernanforderungen", "Adressaten und Pflichten", "Abgrenzung"],
    "satz": ["Voraussetzung", "Aussage"],
}
NAMEN = {
    ("werkzeug", "Wofür"): "Verwendung",
    ("werkzeug", "In einfachen Worten"): "Einfach erklärt",
    ("werkzeug", "Verwendung"): "Einsatz in Verfahren",
    ("formel", "Interpretation"): "Grundidee und Interpretation",
    ("notation", "Beispiel: So liest man es"): "Lesebeispiel",
    ("vergleich", "Wann was"): "Entscheidungshilfe",
    ("problem", "Warum der naive Weg scheitert"): "Grenzen des naiven Ansatzes",
}
LABEL = re.compile(r"^\*\*([^*:\n]+):\*\*[ \t]?(.*)$")
PAAR = "## Voraussetzung und Aussage"


def form(fm):
    return "thema" if wiki.ist_thema(fm) else fm.get("form") or "ohne"


def laden():
    data = {}
    for p in wiki.gather_notes():
        text = p.read_bytes().decode("utf-8")
        fm = wiki.parse_frontmatter(text)
        data[p] = (fm, wiki.split_frontmatter(text)[1], text)
    return data


def formattext(text, art, modus="alle", geschuetzt=()):
    """Nur bekannte Gerüste ändern. Bei Zweifeln den Abschnitt unverändert lassen."""
    _, body = wiki.split_frontmatter(text)
    m = wiki.TITEL_RE.match(body)
    if not m or not text.startswith("---\n") or "\r" in text:
        return text, ["Titel oder Dateiformat prüfen"]
    prefix = text[:len(text)-len(body)]
    if modus != "abschnitte" and m[1] == "#":
        body = body[:m.start(1)] + "#" + body[m.start(1):]
    if modus == "titel":
        return prefix + body, []
    lines = body.split("\n")
    # Keine Änderungen in Code, Formeln oder HTML-Kommentaren.
    visible = {}
    end = None
    for i, line in enumerate(lines):
        s = line.strip()
        if end:
            if re.fullmatch(end, s):
                end = None
            continue
        fence = re.match(r"^(`{3,}|~{3,})", s)
        if fence:
            end = re.escape(fence[1][0]) + "{%d,}" % len(fence[1])
        elif "<!--" in line and "-->" not in line:
            end = ".*-->.*"
        elif s == "$$":
            end = r"\$\$"
        elif i >= body[:m.end()].count("\n"):
            visible[i] = line
    if end:
        return prefix + body, ["Blockende prüfen"]
    heads = {i: l[3:] for i, l in visible.items() if l.startswith("## ")}
    edits, offen = {}, []
    labels = {}
    for i, line in visible.items():
        match = LABEL.fullmatch(line)
        if not match:
            continue
        label, rest = match.groups()
        basis = label.split(" (")[0]
        if basis not in LABELS.get(art, []):
            continue
        if basis != label:
            offen.append("Quellenzusatz bei " + basis)
            continue
        labels[i] = (label, rest)
    if art == "satz":
        pairs = [i for i in heads if lines[i] == PAAR]
        if pairs or labels:
            start = pairs[0] if pairs else -1
            stop = min((i for i in heads if i > start), default=len(lines))
            if (len(pairs) != 1 or PAAR[3:] in geschuetzt or offen or
                    [v[0] for v in labels.values()] != LABELS[art] or
                    not all(start < i < stop for i in labels) or
                    any(l.strip() for l in lines[start+1:min(labels)])):
                return prefix + body, ["Voraussetzung und Aussage einzeln prüfen"]
            edits[start] = ""
    if art == "begriff" and any(l.startswith("**Definition") and i not in labels for i,l in visible.items()):
        return prefix + body, ["Definition mit Quellenzusatz prüfen"]
    for i, (label, rest) in labels.items():
        name = NAMEN.get((art, label), label)
        stop = min((j for j in (*heads, *labels) if j > i), default=len(lines))
        if not rest and not any(l.strip() for l in lines[i+1:stop]):
            return prefix + body, ["Leerer Abschnitt " + name]
        edits[i] = "## " + name + ("\n\n" + rest if rest else "")
    for i, name in heads.items():
        neu = NAMEN.get((art, name))
        if neu and art != "werkzeug":
            if name in geschuetzt:
                offen.append("Verlinkter Abschnitt " + name)
            else:
                edits[i] = "## " + neu
    newheads = [v.split("\n")[0][3:] for v in edits.values() if v]
    if len(set(newheads)) != len(newheads) or set(newheads) & set(heads.values()):
        return prefix + body, ["Doppelte Abschnittsnamen prüfen"]
    for i, replacement in edits.items():
        lines[i] = replacement
    return prefix + "\n".join(lines), offen


def anker(data):
    # Auch eingebettete Abschnitte und lokale Sprungziele schützen.
    targets = defaultdict(set)
    for p, (_, _, text) in data.items():
        for name, head in re.findall(r"\[\[([^#|\]\n]*)#([^|\]\n]+)", wiki.strip_code(text)):
            target = name.split("/")[-1].removesuffix(".md") or p.stem
            targets[wiki.key(target)].add(head.rstrip("\\").strip())
    return targets


def plan(data, modus="alle", art=None):
    targets = anker(data)
    for p, (fm, body, text) in data.items():
        if art and art != form(fm):
            continue
        if p.is_symlink() or not fm or fm.get("__fehler__"):
            yield p, text, text, ["Datei oder Frontmatter prüfen"]
            continue
        neu, offen = formattext(text, form(fm), modus, targets[wiki.key(p.stem)])
        if neu != text and modus != "titel" and targets[wiki.key(p.stem)]:
            # Neue H2 können den Umfang einer bestehenden Einbettung verändern.
            titeltext = formattext(text, form(fm), "titel")[0] if modus == "alle" else text
            if neu != titeltext:
                offen.append("Abschnittsverweise prüfen")
                neu = titeltext
        if neu != text:
            vorher = wiki.fehlende_pflichtteile(fm, body)
            nachher = wiki.fehlende_pflichtteile(fm, wiki.split_frontmatter(neu)[1])
            if set(nachher) - set(vorher):
                offen.append("Pflichtteile prüfen")
                neu = formattext(text, form(fm), "titel")[0] if modus == "alle" else text
        if neu != text or offen:
            yield p, text, neu, offen


def schreiben(p, alt, neu):
    with tempfile.NamedTemporaryFile(dir=p.parent, delete=False) as f:
        temp = Path(f.name)
        f.write(neu)
    try:
        if p.is_symlink() or (p.read_bytes() if p.exists() else None) != alt:
            raise SystemExit(f"Datei inzwischen geändert oder verlinkt: {p}")
        if p.exists():
            temp.chmod(p.stat().st_mode & 0o777)
        temp.replace(p)
    finally:
        temp.unlink(missing_ok=True)


def speichern(status, alt):
    text = json.dumps(status, ensure_ascii=False, indent=2, sort_keys=True)
    schreiben(STATUS, alt, (text + "\n").encode())


def stand():
    return json.loads(STATUS.read_text()) if STATUS.exists() else {}


def version(text):
    return hashlib.sha256(text.encode()).hexdigest()


def aufgaben(data, status):
    for p, (fm, body, text) in data.items():
        if "stub" in wiki.as_list(fm.get("tags")) or fm.get("__fehler__"):
            continue
        name = wiki.nfc(p.stem)
        hashwert = version(text)
        for regel, (ziel, v) in REGELN.items():
            if ziel not in ("*", form(fm)):
                continue
            eintrag = status.get(name, {}).get(regel, {})
            if eintrag.get("version") != v or eintrag.get("hash") != hashwert:
                eintrag = {}
            zustand = eintrag.get("status", "offen")
            umfang = eintrag.get("umfang", "lokal") if zustand == "befund" else None
            yield name, regel, zustand, eintrag.get("grund", ""), hashwert, umfang


def hinweise(data):
    """Maschinell auffällige Notizen zuerst, auch außerhalb der Migrationsliste."""
    themen = {wiki.key(p.stem) for p,(fm,_,_) in data.items() if wiki.ist_thema(fm)}
    for p,(fm,body,_) in data.items():
        text = wiki.FENCE_RE.sub("",body)
        gr = []
        if any(rx.search(text) for rx in (wiki.NACKT_RE,wiki.KLAMMERLINK_RE,wiki.SIEHE_RE)):
            gr.append("Link im Zusammenhang prüfen")
        if wiki.ist_thema(fm) and not (set(map(wiki.key,wiki.find_wikilinks(text))) & (themen-{wiki.key(p.stem)})):
            gr.append("Außenbezug prüfen")
        if fm.get("type") in ("konzept","prozedur") and fm.get("form"):
            k = wiki.kernidee(body)
            if not 3 <= len(wiki.saetze(k)) <= 5 or wiki.FORMEL_RE.search(k):
                gr.append("Einleitung prüfen")
        if any(len(z)>wiki.LANG_ABSATZ for z in text.splitlines()):
            gr.append("Absatzlänge prüfen")
        if gr:
            yield wiki.nfc(p.stem), ", ".join(gr)


def auswahl(data, args):
    status = stand()
    formen = {wiki.nfc(p.stem): form(fm) for p, (fm, _, _) in data.items()}
    signale = dict(hinweise(data))
    treffer = defaultdict(list)
    for name, regel, zustand, grund, h, umfang in aufgaben(data, status):
        if args.form and formen[name] != args.form:
            continue
        if args.notiz and wiki.key(name) != wiki.key(args.notiz):
            continue
        if args.regel and args.regel != regel:
            continue
        if args.umfang and umfang != args.umfang:
            continue
        if args.status != "alle" and zustand not in ([args.status] if args.status else ["befund", "offen"]):
            continue
        treffer[name].append((regel, zustand, umfang, grund, h))
    def prioritaet(name):
        return (not any(x[1]=="befund" for x in treffer[name]),
                name not in signale, list(REGELN).index(treffer[name][0][0]), name)
    for name in sorted(treffer, key=prioritaet)[:args.limit]:
        print(name, formen[name], treffer[name][0][-1], sep=" | ")
        if name in signale:
            print("  Hinweis:", signale[name])
        for regel, zustand, umfang, grund, _ in treffer[name]:
            print("  ", regel, zustand, umfang or "", grund)
    if not treffer:
        print("Keine passenden Aufgaben.")


def erfassen(args):
    p = next((p for p in wiki.gather_notes() if wiki.key(p.stem)==wiki.key(args.name)), None)
    if not p or not args.grund.strip():
        raise SystemExit("Notiz oder Begründung fehlt.")
    text = p.read_bytes().decode()
    fm = wiki.parse_frontmatter(text)
    name = wiki.nfc(p.stem)
    alt = STATUS.read_bytes() if STATUS.exists() else None
    status = json.loads(alt) if alt else {}
    erlaubt = {x[1] for x in aufgaben({p:(fm, "", text)}, status)}
    if args.hash != version(text) or not set(args.regeln) <= erlaubt:
        raise SystemExit("Stand oder Regel passt nicht zur Notiz. Neu prüfen.")
    if args.umfang and args.ergebnis != "befund":
        raise SystemExit("Nur Befunde haben einen Bearbeitungsumfang.")
    for regel in args.regeln:
        status.setdefault(name, {})[regel] = dict(version=REGELN[regel][1], hash=args.hash,
            status=args.ergebnis, grund=" ".join(args.grund.split()), datum=date.today().isoformat())
        if args.ergebnis == "befund":
            status[name][regel]["umfang"] = args.umfang or "lokal"
    speichern(status, alt)
    print(name, args.regeln, args.ergebnis)


def befunde(data):
    """Alle Treffer der technischen Prüfungen, einschließlich der gekürzten Hinweise."""
    notes = list(data)
    for result in (wiki.check_ingested(), wiki.check_index(notes), wiki.check_notes(notes)):
        yield from result.treffer.items()
    import notizwerkzeug
    bad = [f"{n} → {t}#{h}" for n, t, h in notizwerkzeug.validate()]
    if bad:
        yield "Anker", bad
    satz, kurz = [], []
    for p, (fm, body, _) in data.items():
        if not fm.get("form") or "stub" in wiki.as_list(fm.get("tags")):
            continue
        if form(fm) == "satz":
            for k in ("## Voraussetzung", "## Aussage"):
                if not wiki.teil_vorhanden(k, body):
                    satz.append(f"{p.stem} – {k}")
        if fm.get("type") in ("konzept","prozedur") and len(wiki.saetze(wiki.kernidee(body))) < 3:
            kurz.append(p.stem)
    if satz:
        yield "Satzteile", satz
    if kurz:
        yield "Kurze Einleitung", kurz


def weg(code):
    if code.startswith("1"):
        return "Quellen prüfen"
    if code in ("3d", "3n", "3p", "3c", "Kurze Einleitung"):
        return "fix didaktik"
    if code in ("3b", "Satzteile", "3l"):
        return "fix heile / gezieltes fix"
    return "fix struktur"


TITEL = {
    "3b": "Pflichtteile", "3c": "Einleitung", "3d": "Lange Absätze",
    "3n": "Link im Satz", "3p": "Themen ohne Außenlink",
    "3a": "Frontmatter", "3h": "Links", "3j": "Themenzuordnung",
    "3k": "Waisen", "3e": "Namen und Aliase", "3f": "Dateinamen",
    "3l": "Stubs", "Anker": "Abschnittslinks",
}


def bericht(data):
    out = ["## Technische Prüfungen", "", "Alle Treffer mit `python3 ops/pflege.py befunde`. Hinweise erfordern ein Urteil."]
    for code, items in befunde(data):
        gruppe = f"{code} {TITEL[code]}" if code in TITEL else code
        beispiel = items[0].split(".md:", 1)[0].removeprefix("notes/")
        out.append(f"- {gruppe} · {len(items)} · {weg(code)} · z. B. {beispiel}")
    if len(out)==3:
        out.append("Keine Treffer.")
    tasks = list(plan(data))
    titel = sum(wiki.TITEL_RE.match(b) is not None and b.lstrip().startswith("# ") for _,b,_ in data.values())
    rest = [(p, grund) for p, _, _, grund in tasks if grund]
    abschnitte = sum(formattext(text, form(data[p][0]), "titel")[0] != neu for p,text,neu,_ in tasks if text != neu)
    out += ["", "## Format", "", f"- H1-Titel: {titel} · mit automatischen Abschnittsänderungen: {abschnitte} · automatisch anpassbare Notizen: {sum(a!=b for _,a,b,_ in tasks)} · manuell zu prüfende Notizen: {len(rest)}",
            "- `/fix format vorschau` zeigt Änderungen und Zweifelsfälle. Eine Notiz kann beides enthalten."]
    if rest:
        out.append(f"- Beispiel zur Einzelprüfung: [[{rest[0][0].stem}]] – {rest[0][1][0]}")
    out += ["", "## Didaktik", "", "Offen bedeutet ungeprüft. Nur ein belegter Befund ist eine festgestellte Lücke.",
            "", "| Prüfziel | Offen | Befund | Ausreichend | Verbessert | Zurückgestellt |",
            "|---|---:|---:|---:|---:|---:|"]
    counts = defaultdict(Counter)
    details = []
    neufassungen = set()
    for name, regel, state, grund, _, umfang in aufgaben(data, stand()):
        counts[regel][state] += 1
        if state in ("befund","zurueckgestellt"):
            if umfang == "neufassung":
                neufassungen.add(name)
            art = f"{state} ({umfang})" if umfang else state
            details.append(f"- {art} · [[{name}]] · {regel} · {grund}")
    for regel in REGELN:
        out.append("| " + regel + " | " + " | ".join(str(counts[regel][s]) for s in
                   ("offen","befund","ausreichend","verbessert","zurueckgestellt")) + " |")
    out += ["", f"Notizen mit empfohlener Neufassung: {len(neufassungen)}. "
            "`/pflege` wählt die nächsten Schritte anhand der Befunde."]
    out += sorted(details)[:8]
    if len(details)>8:
        out.append("Vollständige Liste mit `pflege.py didaktik --status befund --alle` bzw. `--status zurueckgestellt --alle`.")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    fmt = sub.add_parser("format")
    fmt.add_argument("modus", choices=["alle","titel","abschnitte"], nargs="?", default="alle")
    fmt.add_argument("--form")
    fmt.add_argument("--anwenden", action="store_true")
    fmt.add_argument("--diff", action="store_true")
    b = sub.add_parser("befunde")
    b.add_argument("code", nargs="?")
    d = sub.add_parser("didaktik")
    d.add_argument("--form")
    d.add_argument("--notiz")
    d.add_argument("--regel", choices=REGELN)
    d.add_argument("--status", choices=["alle","offen",*ZUSTAENDE])
    d.add_argument("--umfang", choices=["lokal", "neufassung"])
    d.add_argument("--limit", type=int, default=5)
    d.add_argument("--alle", action="store_const", const=None, dest="limit")
    s = sub.add_parser("status")
    s.add_argument("name")
    s.add_argument("hash")
    s.add_argument("ergebnis", choices=ZUSTAENDE)
    s.add_argument("grund")
    s.add_argument("regeln", choices=REGELN, nargs="+")
    s.add_argument("--umfang", choices=["lokal", "neufassung"])
    args = parser.parse_args()
    if args.cmd == "status":
        return erfassen(args)
    data = laden()
    if args.cmd == "didaktik":
        if args.limit is not None and args.limit < 1:
            parser.error("--limit muss positiv sein")
        return auswahl(data, args)
    if args.cmd == "befunde":
        for code, items in befunde(data):
            if not args.code or code == args.code:
                for item in items:
                    print(code, weg(code), item, sep=" | ")
        return
    # Nur die rein mechanische Umstellung darf vorhandene Urteile fortschreiben.
    altstand = STATUS.read_bytes() if STATUS.exists() else None
    status = json.loads(altstand) if altstand else {}
    fortgeschrieben = False
    n = manuell = 0
    for p, alt, neu, grund in plan(data, args.modus, args.form):
        if grund:
            print("Prüfen", p.name, ", ".join(grund), sep=" | ")
            manuell += 1
        if alt != neu:
            n += 1
            print("Änderung |", p.name)
            if args.diff:
                print("".join(difflib.unified_diff(alt.splitlines(True), neu.splitlines(True), n=1)))
            if args.anwenden:
                schreiben(p, alt.encode(), neu.encode())
                for urteil in status.get(wiki.nfc(p.stem), {}).values():
                    if urteil["hash"] == version(alt):
                        urteil["hash"] = version(neu)
                        fortgeschrieben = True
    if fortgeschrieben:
        speichern(status, altstand)
    print("Angewendet" if args.anwenden else "Vorschau", n, "Notizen,", manuell, "mit Prüfbedarf")


if __name__ == "__main__":
    main()

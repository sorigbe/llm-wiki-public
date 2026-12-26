#!/usr/bin/env python3
"""Sucht Notizen im Wiki. Nur lesend, nur Standardbibliothek, ohne Indexdatei.

Bei jedem Aufruf werden alle Notizen in notes/ eingelesen (rund 0,2 s für 600 Notizen),
das Ergebnis stimmt deshalb immer mit dem aktuellen Stand überein.

Aufruf (aus jedem Ordner, mit dem Pfad zu diesem Skript):
    python3 "<Vault>/ops/suche.py" Begriff [Begriff …]         Notizen zu Begriffen finden
    python3 "<Vault>/ops/suche.py" --thema "Hashverfahren"     Cluster eines Themas
    python3 "<Vault>/ops/suche.py" --links "Hashtabelle"       was die Notiz verlinkt und wer sie verlinkt
    python3 "<Vault>/ops/suche.py" --gliederung "Hashtabelle"  Überschriften mit Zeilennummern
    python3 "<Vault>/ops/suche.py" --dublette "Neuron"         gleicher Begriff schon da? mit Fach, vor dem Anlegen

Optionen:
    --text     auch im Fließtext suchen (sonst nur, wenn Dateiname, Alias und Überschrift nichts ergeben)
    --max N    Treffer je Begriff, Standard 6

Gesucht wird in dieser Reihenfolge (stärkster Treffer zuerst):
    0 Dateiname gleich dem Begriff
    1 Alias gleich dem Begriff (der Begriff hat dann keine eigene Notiz)
    2 Dateiname enthält den Begriff, oder der Begriff ist die gebeugte Form des Dateinamens
    3 Alias enthält den Begriff, oder gebeugte Form eines Alias
    4 Überschrift (ab Ebene 2) enthält den Begriff
    5 Fließtext
Groß-/Kleinschreibung, Leerzeichen und Bindestriche zählen nicht. Mit der Zeilenzahl und den
Zeilennummern der Abschnitte lässt sich eine Notiz gezielt abschnittsweise lesen.
"""
import argparse
import difflib
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "notes"
LINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
TYP_REIHENFOLGE = ["fakt", "konzept", "prozedur"]


def nfc(s):
    return unicodedata.normalize("NFC", s)


def norm(s):
    """Vergleichsform: klein, Umlaute geglättet (Suchbäume = Suchbaume), ohne Leerzeichen und Striche."""
    s = nfc(s).casefold().translate(str.maketrans("äöü", "aou"))
    return re.sub(r"[\s\-_–—]+", "", s)


def strip_quotes(s):
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        s = s[1:-1]
    return s


def parse_frontmatter(text):
    """Gibt (Felder, Zahl der Frontmatter-Zeilen) zurück. Jedes Feld ist eine Liste roher Zeilen."""
    m = re.match(r"---\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
    if not m:
        return {}, 0
    fm, key = {}, None
    for line in m.group(1).split("\n"):
        km = re.match(r"^([A-Za-zÄÖÜäöüß_-]+):[ \t]*(.*)$", line)
        if km and not line[:1].isspace():
            key = km.group(1)
            fm[key] = []
            if km.group(2).strip():
                fm[key].append(km.group(2).strip())
        elif key is not None and line.strip():
            item = line.strip()
            if item.startswith("-"):
                item = item[1:].strip()
            fm[key].append(item)
    return fm, text[: m.end()].count("\n")


def as_list(raw):
    out = []
    for item in raw or []:
        item = item.strip()
        if item.startswith("[") and item.endswith("]") and not item.startswith("[["):
            out += [strip_quotes(x) for x in item[1:-1].split(",") if x.strip()]
        elif item:
            out.append(strip_quotes(item))
    return out


class Note:
    pass


def load():
    notes = []
    for p in sorted(NOTES.glob("*.md")):
        text = p.read_text(encoding="utf-8", errors="replace")
        fm, body_start = parse_frontmatter(text)
        n = Note()
        n.name = nfc(p.stem)
        n.path = "notes/" + p.name
        n.lines = text.split("\n")
        n.body_start = body_start
        n.type = (as_list(fm.get("type")) or [""])[0]
        n.fach = (as_list(fm.get("fach")) or [""])[0]
        n.ist_thema = n.type == "thema" or (as_list(fm.get("ist-thema")) or [""])[0].lower() == "true"
        n.form = (as_list(fm.get("form")) or [""])[0]
        n.thema = [t.strip() for it in fm.get("thema", []) for t in re.findall(r"\[\[([^\]|#]+)", it)]
        n.quellen = as_list(fm.get("quelle"))
        n.aliases = as_list(fm.get("aliases"))
        n.tags = as_list(fm.get("tags"))
        n.stub = "stub" in n.tags
        n.nname = norm(n.name)
        n.naliases = [norm(a) for a in n.aliases]
        n.low = [nfc(line).casefold() for line in n.lines]
        n.headings = []
        fence = False
        for i, line in enumerate(n.lines, 1):
            if i <= body_start:
                continue
            if line.lstrip().startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            hm = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
            if hm:
                n.headings.append((i, len(hm.group(1)), hm.group(2)))
        notes.append(n)
    return notes


def kopf(n):
    art = "thema" if n.ist_thema else "%s/%s" % (n.type or "?", n.form or "–")
    s = "%s — %s" % (n.name, art)
    if n.fach:
        s += " · Fach: " + n.fach
    if n.thema:
        s += " · Thema: " + ", ".join(n.thema)
    if n.stub:
        s += " · Stub"
    return s + " · %d Zeilen" % len(n.lines)


def ziele(n):
    """Alle Link-Ziele im Text einer Notiz (ohne Frontmatter), in der Reihenfolge des ersten Auftretens."""
    seen, out = set(), []
    for line in n.lines[n.body_start:]:
        for t in LINK.findall(line):
            t = nfc(t.strip())
            if t not in seen:
                seen.add(t)
                out.append(t)
    return out


def find(name, notes):
    t = norm(name)
    for n in notes:
        if n.nname == t:
            return n
    for n in notes:
        if t in n.naliases:
            return n
    return None


def vorschlaege(term, notes):
    t = norm(term)
    keys = {}
    for n in notes:
        keys[n.nname] = n.name
        for na in n.naliases:
            keys.setdefault(na, n.name)
    treffer = difflib.get_close_matches(t, list(keys), n=3, cutoff=0.75)
    out = []
    for k in treffer:
        if keys[k] not in out:
            out.append(keys[k])
    return out


def suche(term, notes, mit_text):
    t = norm(term)
    tr = nfc(term).strip().casefold()
    hits = {}

    def add(n, rank, via, cnt=0):
        h = hits.get(n.name)
        if h is None:
            hits[n.name] = [rank, n, [via], cnt]
        else:
            h[0] = min(h[0], rank)
            h[3] = max(h[3], cnt)
            if via not in h[2]:
                h[2].append(via)

    for n in notes:
        if n.nname == t:
            add(n, 0, "Dateiname")
        for a, na in zip(n.aliases, n.naliases):
            if na == t and n.nname != t:
                add(n, 1, "Alias „%s“ (keine eigene Notiz)" % a)
        if len(t) >= 4:
            if t != n.nname:
                if t in n.nname:
                    add(n, 2, "Dateiname enthält den Begriff")
                elif len(n.nname) >= 6 and n.nname in t and len(t) - len(n.nname) <= 3:
                    add(n, 2, "Dateiname (gebeugte Form)")
            for a, na in zip(n.aliases, n.naliases):
                if na == t:
                    continue
                if t in na:
                    add(n, 3, "Alias „%s“ enthält den Begriff" % a)
                elif len(na) >= 6 and na in t and len(t) - len(na) <= 3:
                    add(n, 3, "Alias „%s“ (gebeugte Form)" % a)
            for ln, lvl, h in n.headings:
                if lvl >= 2 and t in norm(h):
                    add(n, 4, "Abschnitt „%s“ (Zeile %d)" % (h, ln))
    if mit_text or not hits:
        for n in notes:
            cnt, first = 0, None
            for i, low in enumerate(n.low, 1):
                if i <= n.body_start:
                    continue
                if tr and tr in low:
                    cnt += 1
                    if first is None:
                        first = i
            if cnt:
                add(n, 5, "Text: %d Zeile%s, erste Stelle Zeile %d" % (cnt, "" if cnt == 1 else "n", first), cnt)
    return sorted(hits.values(), key=lambda h: (h[0], -h[3], h[1].name))


def cmd_suche(terms, notes, mx, mit_text):
    for term in terms:
        print("== %s" % term)
        hits = suche(term, notes, mit_text)
        if not hits:
            print("   Kein Treffer: weder Dateiname noch Alias noch Überschrift noch Text.")
            v = vorschlaege(term, notes)
            if v:
                print("   Ähnlich: " + ", ".join(v))
            continue
        for i, (rank, n, vias, cnt) in enumerate(hits[:mx], 1):
            print("%d. %s" % (i, kopf(n)))
            print("   über: " + "; ".join(vias[:3]) + (" …" if len(vias) > 3 else ""))
            if n.quellen:
                print("   Quelle: " + ", ".join(n.quellen))
        rest = hits[mx:]
        if rest:
            namen = ", ".join(h[1].name for h in rest[:15]) + (" …" if len(rest) > 15 else "")
            print("   + %d weitere: %s" % (len(rest), namen))


def cmd_thema(name, notes):
    n = find(name, notes)
    if n is None:
        print("== %s\n   Keine Notiz mit diesem Namen oder Alias." % name)
        v = vorschlaege(name, notes)
        if v:
            print("   Ähnlich: " + ", ".join(v))
        return
    themen = [n] if n.ist_thema else [find(t, notes) for t in n.thema if find(t, notes)]
    if not n.ist_thema:
        print("(%s ist keine Themen-Notiz, gezeigt werden die Themen, zu denen sie gehört)" % n.name)
    if not themen:
        print("Kein Thema gefunden.")
        return
    for th in themen:
        cluster = [m for m in notes if any(norm(t) == th.nname for t in m.thema)]
        print("== %s  (%s, %d Notizen im Thema)" % (th.name, th.path, len(cluster)))
        sonst = [m for m in cluster if m.type not in TYP_REIHENFOLGE]
        for typ in TYP_REIHENFOLGE + ["sonst"]:
            gruppe = sonst if typ == "sonst" else [m for m in cluster if m.type == typ]
            if not gruppe:
                continue
            print("%s:" % typ)
            for m in sorted(gruppe, key=lambda m: m.name):
                print("  - %s — %s%s" % (m.name, m.form or "–", " (Stub)" if m.stub else ""))


def fach_anzeige():
    """Wert -> Anzeigename aus ops/faecher.md."""
    out = {}
    f = ROOT / "ops" / "faecher.md"
    if f.is_file():
        for line in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\|\s*`([a-z0-9-]+)`\s*\|\s*([^|]+?)\s*\|", line)
            if m:
                out[m.group(1)] = m.group(2)
    return out


def cmd_dublette(term, notes):
    """Gleicher Begriff schon da? Prüft Dateiname und Alias (auch ohne Klammerzusatz) über alle Fächer."""
    t = norm(term)
    anz = fach_anzeige()
    treffer = []
    for n in notes:
        basis = norm(re.sub(r"\s*\([^()]+\)$", "", n.name))
        if n.nname == t or basis == t:
            treffer.append((n, "Dateiname"))
        elif t in n.naliases:
            treffer.append((n, "Alias"))
    print("== %s" % term)
    if not treffer:
        ahnlich = [h for h in suche(term, notes, False) if h[0] in (2, 3)][:5]
        print("   Kein Treffer über Dateiname oder Alias: neu anlegen.")
        if ahnlich:
            print("   Ähnlich (prüfen, ob dieselbe Sache): " + ", ".join(
                "%s [%s]" % (h[1].name, h[1].fach or "ohne Fach") for h in ahnlich))
        return
    for n, via in treffer:
        print("   %s — %s · Fach: %s · %s" % (n.name, "thema" if n.ist_thema else "%s/%s" % (n.type or "?", n.form or "–"),
                                              n.fach or "ohne Fach", via))
    print("   Dieselbe Sache: ergänzen, nicht neu anlegen (auch bei einer Quelle aus einem anderen Fach; die Notiz bleibt in ihrem Fach).")
    print("   Nur derselbe Name für eine andere Sache: Homonym, beide mit Klammerzusatz: " + ", ".join(
        "%s (%s)" % (re.sub(r"\s*\([^()]+\)$", "", n.name), anz.get(n.fach, n.fach or "?")) for n, _ in treffer) + " und die neue mit dem Zusatz ihres Fachs.")
    print("   Unklar, welcher Fall: dem Nutzer in einem Satz die Frage stellen, nicht raten.")


def cmd_links(name, notes):
    n = find(name, notes)
    if n is None:
        print("== %s\n   Keine Notiz mit diesem Namen oder Alias." % name)
        return
    vorhanden = {m.nname: m for m in notes}
    print("== %s" % kopf(n))
    print("Verlinkt auf:")
    for t in ziele(n):
        m = vorhanden.get(norm(t))
        print("  - %s%s" % (t, "" if m else "  (keine Datei dieses Namens)"))
    eingehend = sorted(m.name for m in notes if m is not n and any(norm(t) == n.nname for t in ziele(m)))
    print("Verlinkt von (%d):" % len(eingehend))
    for x in eingehend:
        print("  - %s" % x)


def cmd_gliederung(name, notes):
    n = find(name, notes)
    if n is None:
        print("== %s\n   Keine Notiz mit diesem Namen oder Alias." % name)
        return
    print("== %s  (%s, %d Zeilen)" % (n.name, n.path, len(n.lines)))
    for ln, lvl, h in n.headings:
        print("%5d  %s%s" % (ln, "  " * (lvl - 1), h))


def main():
    ap = argparse.ArgumentParser(description="Sucht Notizen im Wiki (nur lesend).")
    ap.add_argument("begriffe", nargs="*", help="Suchbegriffe; Begriffe mit Leerzeichen in Anführungszeichen")
    ap.add_argument("--thema", metavar="NAME", help="Cluster eines Themas (Themen-Notiz oder eine Notiz des Themas)")
    ap.add_argument("--links", metavar="NAME", help="ausgehende und eingehende Links einer Notiz")
    ap.add_argument("--gliederung", metavar="NAME", help="Überschriften einer Notiz mit Zeilennummern")
    ap.add_argument("--dublette", metavar="NAME", help="prüft vor dem Anlegen, ob der Begriff schon existiert (mit Fach)")
    ap.add_argument("--text", action="store_true", help="immer auch im Fließtext suchen")
    ap.add_argument("--max", type=int, default=6, metavar="N", help="Treffer je Begriff (Standard 6)")
    args = ap.parse_args()
    if not NOTES.is_dir():
        sys.exit("notes/ nicht gefunden: %s" % NOTES)
    notes = load()
    if args.thema:
        cmd_thema(args.thema, notes)
    elif args.dublette:
        cmd_dublette(args.dublette, notes)
    elif args.links:
        cmd_links(args.links, notes)
    elif args.gliederung:
        cmd_gliederung(args.gliederung, notes)
    elif args.begriffe:
        cmd_suche(args.begriffe, notes, args.max, args.text)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()

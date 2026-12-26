#!/usr/bin/env python3
"""Misst eine Quelle in raw/ vor dem Ingest und zeigt, was davon noch offen ist. Nur lesend.

Aufruf (im Vault-Root):
    python3 -I ops/umfang.py "raw/<datei>"                 # Messung, Kapitel, offene Teile
    python3 -I ops/umfang.py "raw/<datei>" --ziel 200000   # offene Kapitel zu Teilen bis etwa 200000 Zeichen gruppieren
    python3 -I ops/umfang.py "raw/<datei>" --kapitel "3 Linear Regression"   # was für „nur Kapitel …“ zu lesen ist
    python3 -I ops/umfang.py "raw/<datei>" --log "1 Introduction"   # LOG-Zusatz für ein Kapitel (auch nach dem Ingest)
    python3 -I ops/umfang.py "raw/<datei>" --log-seiten 36-57       # LOG-Zusatz für „nur Seite a–b“
    python3 -I ops/umfang.py "raw/<datei>" --log                    # LOG-Zusatz für die ganze Quelle

Ausgabe: Prüfsumme gegen ops/INGESTED.md (schon verarbeitet?), Seiten, Zeichen, geschätzte Token,
textarme Seiten (vermutlich Bild, Diagramm oder Formel), Kapitel aus dem Inhaltsverzeichnis des PDFs
mit Zeichen (ohne Seitenangaben, denn Kapitelgrenzen liegen oft mitten auf einer Seite), je Kapitel: fertig (Zeile `<datei> (Kapitel: …)` in INGESTED.md), teilweise
oder offen. Geschnitten wird nur an Kapitelgrenzen, nie mitten im Kapitel; ein Kapitel über dem Ziel steht allein.
Eine Empfehlung „ein Lauf oder mehrere“ gibt es bewusst nicht: Der Schwellenwert ist nicht gemessen.
Hat das PDF kein brauchbares Inhaltsverzeichnis (keines, oder eine Marke je Folie), steht die Quelle als ein Stück da.
--log gibt eine Zeile für den LOG-Eintrag aus: `; Umfang: <Kapitel>, <Zeichen> Zeichen, ~<Token> Token (Schätzung)`,
mit Kapitelname statt Seiten; Seiten nur bei „nur Seite a–b“. Die Zeile hängt der Ingest an den LOG-Eintrag an.
Benötigt `pdftotext` und `pdfinfo`; `pypdf` ist optional (ohne es keine Kapitel).
"""
import hashlib
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZEICHEN_JE_TOKEN = 3.7  # grobe Schätzung, wird durch gemessene Werte ersetzt
TEXTARM = 150           # weniger Zeichen auf einer Seite: vermutlich Bild, Diagramm oder Formel


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def norm(s: str) -> str:
    s = nfc(s).casefold().translate(str.maketrans("äöüß", "aous"))
    return re.sub(r"[^a-z0-9]+", "", s)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ingested():
    """(Hashes → Name, Name → Kapitelbezeichnungen) aus ops/INGESTED.md."""
    summen, kapitel = {}, {}
    p = ROOT / "ops" / "INGESTED.md"
    for zeile in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^- (.+?) \| sha256:([0-9a-f]{64})\s*$", zeile)
        if m:
            summen[m.group(2)] = nfc(m.group(1))
            continue
        m = re.match(r"^- (.+?) \(Kapitel: (.+)\)\s*$", zeile)
        if m:
            kapitel.setdefault(nfc(m.group(1)), []).append(m.group(2).strip())
    return summen, kapitel


def seiten_text(pdf: Path) -> list[str]:
    out = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, check=True).stdout
    seiten = out.decode("utf-8", "replace").split("\f")
    if seiten and not seiten[-1].strip():
        seiten.pop()
    return seiten


def gliederung(pdf: Path, n: int):
    """Kapitel aus den Lesezeichen: Liste (Titel, von, bis, [Unterabschnitte]) oder (None, Grund)."""
    try:
        from pypdf import PdfReader
    except ImportError:
        return None, "pypdf fehlt"
    try:
        r = PdfReader(str(pdf))
        outline = r.outline
    except Exception as e:  # defekte Lesezeichen
        return None, f"Lesezeichen nicht lesbar ({type(e).__name__})"
    if not outline:
        return None, "kein Inhaltsverzeichnis im PDF"

    def lies(liste):
        eintraege = []
        for x in liste:
            if isinstance(x, list):
                if eintraege:
                    eintraege[-1][2] = lies(x)
                continue
            try:
                seite = r.get_destination_page_number(x) + 1
            except Exception:
                continue
            eintraege.append([re.sub(r"\s+", " ", str(x.title)).strip(), seite, []])
        return eintraege

    oben = lies(outline)
    if len(oben) == 1 and oben[0][2]:  # ein Titel als Wurzel: Kapitel liegen darunter
        oben = oben[0][2]
    if len(oben) < 2:
        return None, "weniger als zwei Kapitel im Inhaltsverzeichnis"
    if len(oben) > max(40, n // 2):
        return None, f"{len(oben)} Lesezeichen bei {n} Seiten (vermutlich eine Marke je Folie)"

    def mit_enden(eintraege, ende):
        ergebnis = []
        for i, (titel, von, subs) in enumerate(eintraege):
            bis = (eintraege[i + 1][1] - 1) if i + 1 < len(eintraege) else ende
            bis = max(bis, von)
            ergebnis.append((titel, von, bis, mit_enden(subs, bis) if subs else []))
        return ergebnis

    return mit_enden(oben, n), None


def ohne_nummer(s: str) -> str:
    return re.sub(r"^[\d.]+\s*", "", s).strip()


def passt(titel: str, marke: str) -> bool:
    a, b = norm(ohne_nummer(titel)), norm(ohne_nummer(marke))
    return a != "" and a == b  # nur gleiche Titel: „Reihen“ erledigt nicht „Potenzreihen“


# Vor- und Nachspann eines Buchs zählt nicht als Kapitel, das noch zu ingestieren wäre
BEIWERK = re.compile(r"^(preface|foreword|contents|table of contents|index|notation|bibliography|references|"
                     r"contributors\b.*|variants of\b.*|hints and solutions\b.*|.*documentation license|"
                     r"vorwort|inhalt(sverzeichnis)?|literatur(verzeichnis)?|stichwortverzeichnis)$", re.I)


def kapitel_stand(kapitel, marken):
    """Je Kapitel (Titel, von, bis, Unterabschnitte, Status, offene Stücke); dazu die nicht zugeordneten Zeilen."""
    benutzt = set()

    def fertig(titel):
        for i, m in enumerate(marken):
            if passt(titel, m):
                benutzt.add(i)
                return True
        return False

    stand = []
    for titel, von, bis, subs in kapitel:
        offen = []
        if fertig(titel):
            status = "fertig"
        elif subs:
            erledigt = [fertig(s[0]) for s in subs]
            if all(erledigt):
                status = "fertig"
            elif any(erledigt):
                status = "teilweise"
                offen = [(s[0], s[1], s[2]) for s, ok in zip(subs, erledigt) if not ok]
            else:
                status = "offen"
        else:
            status = "offen"
        if status == "offen":
            offen = [(titel, von, bis)]
        stand.append((titel, von, bis, subs, status, offen))
    return stand, [m for i, m in enumerate(marken) if i not in benutzt]


def teilstand(pfad: Path, marken):
    """Kurzer Stand einer Quelle mit Kapitelzeilen. None, wenn alle Kapitel fertig sind."""
    try:
        from pypdf import PdfReader
        n = len(PdfReader(str(pfad)).pages)
    except Exception:
        return f"{len(marken)} Kapitelzeilen, Stand nicht messbar (pypdf fehlt oder PDF nicht lesbar)"
    kapitel, grund = gliederung(pfad, n)
    if kapitel is None:
        return f"{len(marken)} Kapitelzeilen, Stand nicht messbar ({grund})"
    stand = [s for s in kapitel_stand(kapitel, marken)[0] if not BEIWERK.match(s[0])]
    rest = [s for s in stand if s[4] != "fertig"]
    if not rest:
        return None
    text = f"{len(stand) - len(rest)} von {len(stand)} Kapiteln fertig"
    for titel, _, _, subs, status, offen in rest:
        if status == "teilweise":
            text += f", „{titel}“ teilweise ({len(subs) - len(offen)} von {len(subs)} Abschnitten)"
    return text + f"; nächstes offenes Stück: „{rest[0][5][0][0]}“"


def finde(kapitel, name: str):
    """Einträge zum Namen als (Titel, von, bis, Titel der folgenden Überschrift, letzte Leseseite).

    „Kapitel > Abschnitt“ macht gleiche Titel eindeutig; sonst gewinnt das Kapitel vor dem Abschnitt.
    """
    flach = []  # (Ebene, Titel des Oberkapitels, Titel, von, bis)
    for titel, von, bis, subs in kapitel:
        flach.append((0, "", titel, von, bis))
        flach.extend((1, titel, s[0], s[1], s[2]) for s in subs)

    def gleich(a, b):
        return norm(a) == norm(b) or norm(ohne_nummer(a)) == norm(ohne_nummer(b))

    oben, _, unten = name.rpartition(" > ")
    treffer = [i for i, e in enumerate(flach) if gleich(e[2], unten) and (not oben or gleich(e[1], oben))]
    if any(flach[i][0] == 0 for i in treffer):
        treffer = [i for i in treffer if flach[i][0] == 0]
    ergebnis = []
    for i in treffer:
        ebene, _, titel, von, bis = flach[i]
        folgt = next((e for e in flach[i + 1:] if e[0] <= ebene), None)
        # Die folgende Überschrift kann mitten auf ihrer Startseite stehen: diese Seite gehört noch zum Lesen
        ergebnis.append((titel, von, bis, folgt[2] if folgt else None, max(bis, folgt[3]) if folgt else bis))
    return ergebnis


def lese_bereiche(pfad: Path, namen) -> int:
    """Zu „nur Kapitel …“: Leseseiten samt Anfangs- und Endüberschrift."""
    kapitel, grund = gliederung(pfad, len(seiten_text(pfad)))
    if kapitel is None:
        print(f"Keine Kapitel ({grund}).")
        return 1
    fehler = 0
    for name in namen:
        treffer = finde(kapitel, name)
        if len(treffer) != 1:
            print(f"Kapitel „{name}“ nicht eindeutig im Inhaltsverzeichnis ({len(treffer)} Treffer).")
            fehler = 1
            continue
        titel, von, _, folgt, ende = treffer[0]
        print(f"„{titel}“: PDF-Seiten {von}–{ende} lesen; verarbeiten ab der Überschrift „{titel}“"
              + (f" bis vor die Überschrift „{folgt}“." if folgt else " bis zum Ende."))
    return fehler


def tok(z: int) -> str:
    return f"~{round(z / ZEICHEN_JE_TOKEN, -2):.0f} Token (Schätzung)"


def log_zeile(pfad: Path, kapitel_name, seitenbereich) -> int:
    """Gibt den LOG-Zusatz zum Umfang aus. Kapitel nach Titel, sonst Seitenbereich, sonst ganze Quelle."""
    if pfad.suffix.lower() != ".pdf":
        z = len(pfad.read_text(encoding="utf-8", errors="replace"))
        print(f"; Umfang: ganze Quelle, {z} Zeichen, {tok(z)}")
        return 0
    seiten = seiten_text(pfad)
    n = len(seiten)
    je = [len(re.sub(r"\s+", "", t)) for t in seiten]
    if seitenbereich:
        von, bis = seitenbereich
        if not 1 <= von <= bis <= n:
            print(f"Seitenbereich außerhalb 1–{n}")
            return 1
        z = sum(je[von - 1:bis])
        print(f"; Umfang: Seite {von}–{bis}, {z} Zeichen, {tok(z)}")
        return 0
    if kapitel_name:
        kapitel, grund = gliederung(pfad, n)
        if kapitel is None:
            print(f"Keine Kapitel ({grund}); --log ohne Kapitel oder --log-seiten verwenden.")
            return 1
        treffer = finde(kapitel, kapitel_name)
        if len(treffer) != 1:
            print(f"Kapitel „{kapitel_name}“ nicht eindeutig im Inhaltsverzeichnis ({len(treffer)} Treffer).")
            return 1
        t, v, b = treffer[0][:3]
        z = sum(je[v - 1:b])
        print(f"; Umfang: Kapitel {t}, {z} Zeichen, {tok(z)}")
        return 0
    z = sum(je)
    print(f"; Umfang: ganze Quelle, {z} Zeichen, {tok(z)}")
    return 0


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--log" in sys.argv or "--log-seiten" in sys.argv:
        kap = sb = None
        for opt in ("--log", "--log-seiten"):
            if opt in sys.argv:
                i = sys.argv.index(opt)
                wert = sys.argv[i + 1] if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--") else None
                if wert in args:
                    args.remove(wert)
                if opt == "--log":
                    kap = wert
                else:
                    m = re.fullmatch(r"(\d+)\D+(\d+)", wert or "")
                    if not m:
                        print("--log-seiten braucht a-b, z. B. 36-57")
                        return 2
                    sb = (int(m.group(1)), int(m.group(2)))
        if len(args) != 1:
            print(__doc__)
            return 2
        pf = Path(args[0])
        pf = pf if pf.is_absolute() else ROOT / pf
        if not pf.is_file():
            print("Datei fehlt:", pf)
            return 1
        return log_zeile(pf, kap, sb)
    if "--kapitel" in sys.argv:
        if len(args) < 2:
            print(__doc__)
            return 2
        pf = Path(args[0])
        pf = pf if pf.is_absolute() else ROOT / pf
        if not pf.is_file():
            print("Datei fehlt:", pf)
            return 1
        return lese_bereiche(pf, args[1:])
    ziel = None
    if "--ziel" in sys.argv:
        i = sys.argv.index("--ziel")
        ziel = int(sys.argv[i + 1])
        args = [a for a in args if a != sys.argv[i + 1]]
    if len(args) != 1:
        print(__doc__)
        return 2
    pfad = Path(args[0])
    if not pfad.is_absolute():
        pfad = ROOT / pfad
    if not pfad.is_file():
        print("Datei fehlt:", pfad)
        return 1
    name = nfc(pfad.name)
    summe = sha256(pfad)
    summen, kapitel_marken = ingested()
    print(f"Quelle: {name}")
    stand_offen = name in kapitel_marken and pfad.suffix.lower() == ".pdf" and teilstand(pfad, kapitel_marken[name])
    if summe in summen and not stand_offen:
        print(f"Schon verarbeitet: Prüfsumme steht in INGESTED.md (Eintrag „{summen[summe]}“). Nichts zu tun.")
        return 0
    if summe in summen:
        print(f"Teilweise ingestiert (Prüfsumme bekannt, {len(kapitel_marken[name])} Kapitelzeilen): offene Kapitel folgen.")
    else:
        print("Prüfsumme: neu" + (f" (zum Namen gibt es {len(kapitel_marken[name])} Kapitelzeilen: neue Fassung)"
                              if name in kapitel_marken else ""))
    if pfad.suffix.lower() != ".pdf":
        zeichen = len(pfad.read_text(encoding="utf-8", errors="replace")) if pfad.suffix.lower() == ".md" else None
        print("Keine PDF: keine Seiten- und Kapitelmessung." + (f" {zeichen} Zeichen (~{round(zeichen / ZEICHEN_JE_TOKEN / 1000)}k Token)." if zeichen else ""))
        return 0

    seiten = seiten_text(pfad)
    n = len(seiten)
    je = [len(re.sub(r"\s+", "", s)) for s in seiten]
    gesamt = sum(je)
    arm = [i + 1 for i, c in enumerate(je) if c < TEXTARM]
    print(f"Umfang: {n} Seiten, {gesamt} Zeichen (~{round(gesamt / ZEICHEN_JE_TOKEN / 1000)}k Token als Text, grobe Schätzung)")
    print(f"Textarme Seiten (unter {TEXTARM} Zeichen, vermutlich Bild, Diagramm oder Formel): {len(arm)}"
          + (f" ({', '.join(map(str, arm[:25]))}{' …' if len(arm) > 25 else ''})" if arm else ""))

    def zeichen(von, bis):
        return sum(je[von - 1:bis])

    kapitel, grund = gliederung(pfad, n)
    if kapitel is None:
        print(f"Kapitel: keine ({grund}). Die Quelle gilt als ein Stück, Seite 1–{n}.")
        return 0

    stand, unbekannt = kapitel_stand(kapitel, kapitel_marken.get(name, []))
    einheiten = []  # offene Stücke: (Bezeichnung, von, bis)
    print(f"\nKapitel nach Inhaltsverzeichnis ({sum(not BEIWERK.match(s[0]) for s in stand)}):")
    for titel, von, bis, subs, status, offen in stand:
        if BEIWERK.match(titel):
            continue
        # gleicht ein Abschnittstitel einem Kapiteltitel, nennt der Aufruf das Kapitel mit
        einheiten.extend((f"{titel} > {o[0]}" if o[0] != titel and any(o[0] == k[0] for k in kapitel) else o[0], o[1], o[2])
                         for o in offen)
        print(f"  {status:10} {zeichen(von, bis):>7} Zeichen  {titel}"
              + (f"  ({len(subs)} Abschnitte)" if subs else ""))
    if unbekannt:
        print("Kapitelzeilen in INGESTED.md ohne passendes Kapitel im Inhaltsverzeichnis (Titel weicht ab):")
        for m in unbekannt:
            print("  -", m)

    if not einheiten:
        print("\nOffen: nichts. Alle Kapitel haben eine Zeile in INGESTED.md.")
        return 0
    offen_zeichen = sum(zeichen(v, b) for _, v, b in einheiten)
    print(f"\nOffen: {len(einheiten)} Stück(e), {offen_zeichen} Zeichen (~{round(offen_zeichen / ZEICHEN_JE_TOKEN / 1000)}k Token)")
    if ziel is None:
        print("Teilung: nicht angefordert (mit --ziel <Zeichen> werden offene Kapitel zu Teilen gruppiert).")
        return 0
    teile, akt, akt_z = [], [], 0
    for e in einheiten:
        z = zeichen(e[1], e[2])
        if akt and akt_z + z > ziel:
            teile.append(akt)
            akt, akt_z = [], 0
        akt.append(e)
        akt_z += z
    if akt:
        teile.append(akt)
    print(f"Teilung nur an Kapitelgrenzen, Ziel {ziel} Zeichen je Teil: {len(teile)} Teil(e)")
    for i, t in enumerate(teile, 1):
        print(f"  Teil {i}: {sum(zeichen(e[1], e[2]) for e in t)} Zeichen: " + "; ".join(e[0] for e in t))
        print(f'    /ingest "raw/{name}" nur Kapitel ' + ", ".join(f'"{e[0]}"' for e in t))
    return 0


if __name__ == "__main__":
    sys.exit(main())

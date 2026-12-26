#!/usr/bin/env python3
"""Findet zu Quellen in raw/ die gleiche Datei in einem Modulordner.

Verglichen wird über die SHA-256-Prüfsumme, nicht über den Namen, damit eine
Quelle auch dann gefunden wird, wenn sie in raw/ anders heißt. Nur lesend.

Aufruf (im Vault-Root):
    python3 ops/modulname.py "raw/Vorlesung 1 Einleitung.pdf" [weitere …]
    python3 ops/modulname.py --alle        # alle Quellen in raw/

Ausgabe je Quelle: Name in raw/ → Name im Modul (Modulordner), oder „kein Treffer".
Gesucht wird in den Studiengangordnern neben dem Vault (z. B. `02 Bachelor`).
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDIUM = ROOT.parent
SUFFIXE = {".pdf", ".md", ".pptx", ".docx"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def modulordner() -> list[Path]:
    """Alle Ordner der Studiengänge außer dem Vault selbst und der Organisation."""
    return [p for p in STUDIUM.iterdir()
            if p.is_dir() and p != ROOT and p.name[:2].isdigit()
            and not p.name.startswith(("00", "01", "98"))]


def modul_index(groessen: set[int]) -> dict[str, list[Path]]:
    """Prüfsummen nur für Dateien berechnen, deren Größe zu einer gesuchten Quelle passt."""
    idx: dict[str, list[Path]] = {}
    for basis in modulordner():
        for p in basis.rglob("*"):
            if p.is_file() and p.suffix.lower() in SUFFIXE:
                try:
                    if p.stat().st_size in groessen:
                        idx.setdefault(sha256(p), []).append(p)
                except OSError:
                    continue
    return idx


def main() -> None:
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if args == ["--alle"]:
        quellen = sorted(p for p in (ROOT / "raw").iterdir() if p.is_file() and not p.name.startswith("."))
    else:
        quellen = [ROOT / a if not a.startswith("/") else Path(a) for a in args]
    fehlt = [q for q in quellen if not q.exists()]
    for q in fehlt:
        print(f"{q.name} → Datei nicht gefunden")
    quellen = [q for q in quellen if q.exists()]
    idx = modul_index({q.stat().st_size for q in quellen})
    for q in quellen:
        treffer = idx.get(sha256(q), [])
        if not treffer:
            print(f"{q.name} → kein Treffer in den Modulordnern")
        for t in treffer:
            ordner = t.parent.relative_to(STUDIUM)
            gleich = " (Name identisch)" if t.name == q.name else ""
            print(f"{q.name} → {t.name}  [{ordner}]{gleich}")


if __name__ == "__main__":
    main()

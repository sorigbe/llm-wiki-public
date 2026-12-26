"""Regressionstests mit isolierten Notizen. Aufruf: python3 ops/test_pflege.py"""
import contextlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import pflege as pf


class PflegeTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for obj, attr, value in [(pf.wiki, "NOTES", root), (pf, "STATUS", root / "stand.json")]:
            mock = patch.object(obj, attr, value)
            mock.start()
            self.addCleanup(mock.stop)
        self.p = root / "Test.md"
        self.text = ("---\nform: satz\ntype: konzept\n---\n# Test\n\n## Voraussetzung und Aussage\n\n"
                     "**Voraussetzung:** P\n\n**Aussage:** A\n\n## Beweis\nBegründung.\n")
        self.p.write_text(self.text)

    def cli(self, *args):
        buf = io.StringIO()
        with patch("sys.argv", ["pflege.py", *args]), contextlib.redirect_stdout(buf):
            pf.main()
        return buf.getvalue()

    def test_vorschau_und_wiederholung(self):
        self.cli("format", "--diff")
        self.assertEqual(self.p.read_text(), self.text)
        self.cli("format", "--anwenden")
        neu = self.p.read_text()
        self.assertIn("## Voraussetzung\n\nP", neu)
        self.assertIn("## Aussage\n\nA", neu)
        self.assertFalse(list(pf.plan(pf.laden())))
        self.assertIn("## Test", neu)

    def test_code_und_verweise(self):
        block = "```md\n**Aussage:** Text\n# Test\n```\n"
        self.p.write_text(self.text + block)
        self.assertIn(block, pf.formattext(self.p.read_text(), "satz")[0])
        (self.p.parent / "Link.md").write_text("---\ntype: fakt\n---\n# Link\n![[Test#Voraussetzung und Aussage]]")
        self.cli("format", "--anwenden")
        self.assertEqual(self.p.read_text(), (self.text + block).replace("# Test", "## Test", 1))

    def test_geaenderte_datei(self):
        with self.assertRaises(SystemExit):
            pf.schreiben(self.p, b"anderer Stand", b"neu")
        self.assertEqual(self.p.read_text(), self.text)

    def test_status_und_versionen(self):
        h = pf.version(self.text)
        self.cli("status", "Test", h, "befund", "Schritt fehlt", "beweisidee")
        self.cli("status", "Test", h, "ausreichend", "klar", "visualisierung")
        self.cli("status", "Test", h, "zurueckgestellt", "unklar", "verstaendlichkeit")
        self.cli("format", "--anwenden")
        self.assertIn("Schritt fehlt", self.cli("didaktik"))
        self.assertNotIn("visualisierung", self.cli("didaktik"))
        self.assertIn("unklar", self.cli("didaktik", "--status", "zurueckgestellt"))
        with self.assertRaises(SystemExit):
            self.cli("status", "Test", h, "verbessert", "neu", "beweisidee")
        with patch.dict(pf.REGELN, {"visualisierung": ("*", 2)}):
            self.assertIn("visualisierung offen", self.cli("didaktik"))
            self.assertIn("Schritt fehlt", self.cli("didaktik"))
        self.p.write_text(self.text + "Änderung")
        self.assertIn("beweisidee offen", self.cli("didaktik"))
        self.cli("status", "Test", pf.version(self.p.read_text()), "verbessert", "erklärt", "beweisidee")
        self.assertNotIn("beweisidee", self.cli("didaktik"))

    def test_neufassung(self):
        h = pf.version(self.text)
        self.cli("status", "Test", h, "befund", "Aufbau", "beweisidee", "--umfang", "neufassung")
        self.cli("status", "Test", h, "befund", "Einstieg", "verstaendlichkeit", "--umfang", "neufassung")
        self.cli("status", "Test", h, "befund", "Bild", "visualisierung")
        result = self.cli("didaktik", "--umfang", "neufassung", "--limit", "1")
        self.assertIn("befund neufassung Aufbau", result)
        self.assertNotIn("Bild", result)
        with patch.object(pf, "befunde", return_value=[]):
            bericht = "\n".join(pf.bericht(pf.laden()))
        self.assertIn("Notizen mit empfohlener Neufassung: 1.", bericht)
        self.assertIn("befund (neufassung)", bericht)
        self.cli("format", "--anwenden")
        self.assertIn("Aufbau", self.cli("didaktik", "--umfang", "neufassung"))
        self.p.write_text(self.text + "Überarbeitet")
        self.assertIn("Keine passenden", self.cli("didaktik", "--umfang", "neufassung"))

    def test_altbefund_und_gezielte_pruefung(self):
        h = pf.version(self.text)
        self.cli("status", "Test", h, "befund", "Unklar", "beweisidee")
        alt = pf.stand()
        del alt["Test"]["beweisidee"]["umfang"]
        with patch.object(pf, "stand", return_value=alt):
            self.assertIn("Unklar", self.cli("didaktik", "--umfang", "lokal"))
            self.assertIn("Keine passenden", self.cli("didaktik", "--umfang", "neufassung"))
        with self.assertRaises(SystemExit):
            self.cli("status", "Test", h, "verbessert", "Klar", "beweisidee", "--umfang", "lokal")
        self.cli("status", "Test", h, "verbessert", "Klar", "beweisidee")
        self.assertIn("verbessert", self.cli("didaktik", "--notiz", "Test", "--status", "alle"))
        self.assertIn("Keine passenden", self.cli("didaktik", "--umfang", "lokal"))

    def test_formfilter(self):
        self.cli("format", "--form", "modell", "--anwenden")
        self.assertEqual(self.p.read_text(), self.text)
        self.assertIn("Keine passenden", self.cli("didaktik", "--form", "modell"))
        with self.assertRaises(SystemExit):
            self.cli("status", "Test", pf.version(self.text), "befund", "Test", "annahmen")


if __name__ == "__main__":
    unittest.main()

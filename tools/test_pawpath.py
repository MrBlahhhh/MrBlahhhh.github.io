"""Check the Pawpath C6 Rev E1 article, BOM, media, and privacy boundaries."""
import re
import unittest
from xml.etree import ElementTree as ET
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
POST = (SITE / "_posts/2026-12-28-pawpath-dog-tracker.md").read_text()
ARTICLE = (SITE / "_includes/pawpath-feature.html").read_text()
CIRCUITS = (SITE / "_includes/pawpath-schematics.html").read_text()
PAGE = ARTICLE.replace("{% include pawpath-schematics.html %}", CIRCUITS)
BOM = (SITE / "_includes/pawpath-bom.html").read_text()
ART = (SITE / "_data/post_art.yml").read_text()
MEDIA = SITE / "assets/images/pawpath"


class PawpathPost(unittest.TestCase):
    def test_metadata(self):
        self.assertIn("Pawpath C6", POST)
        self.assertIn("{% include pawpath-feature.html %}", POST)
        self.assertIn("rev-e-collar.webp", POST)
        self.assertIn("pawpath-dog-tracker:", ART)
        self.assertTrue((MEDIA / "rev-e-collar.webp").is_file())

    def test_required_sections(self):
        for anchor in ("power", "inside", "app", "schematic", "pcb", "parts"):
            self.assertIn(f'id="{anchor}"', PAGE)
        self.assertIn("{% include pawpath-bom.html %}", ARTICLE)
        self.assertIn("$155.02 for five", ARTICLE)
        for anchor in re.findall(r'href="#([a-z]+)"', ARTICLE):
            self.assertEqual(PAGE.count(f'id="{anchor}"'), 1)

    def test_current_design_only(self):
        feature = POST + PAGE + BOM + ART.split("pawpath-dog-tracker:")[1].split("\n\n")[0]
        for obsolete in ("Rev B", "50 × 46", "ICM-42607", "assembly.mp4", "pawpath/cover.jpg", "$49"):
            self.assertNotIn(obsolete, feature)
        for current in ("Rev E1", "68 × 32", "SC7U22THTR", "ATGM336H-5N31", "38.1 mm", "paw-overview"):
            self.assertIn(current, feature)
        self.assertIn('id="s-ble">', ARTICLE)
        self.assertIn("20.1 days", ARTICLE)
        self.assertIn("13.7", ARTICLE)

    def test_function_drawings(self):
        self.assertIn("{% include pawpath-schematics.html %}", ARTICLE)
        self.assertNotIn("rev-e1-schematic.png", PAGE)
        sections = re.findall(r'<section class="sheet" id="paw-[^"]+">.*?</section>', CIRCUITS, re.S)
        self.assertEqual(len(sections), 13)
        targets = re.findall(r'<a class="ovlink" href="#([^"]+)"', sections[0])
        self.assertEqual(len(targets), 12)
        self.assertEqual(len(set(targets)), 12)
        pins = {}
        for index, section in enumerate(sections):
            self.assertIn(f'<div class="tb"><span class="no">{index:02d}</span>', section)
            self.assertRegex(section, r'<figure class="sch"><div class="scroll"[^>]*>\s*<svg')
            self.assertIn("<figcaption>", section)
            svg = ET.fromstring(re.search(r"<svg .*?</svg>", section, re.S)[0])
            if not index:
                continue
            sid = re.search(r'id="([^"]+)"', section)[1]
            self.assertIn(sid, targets)
            self.assertIn('href="#paw-overview"', section)
            self.assertIn(f'data-enlarge="{sid}"', section)
            for symbol in svg.findall(".//g[@data-ref]"):
                ref = symbol.get("data-ref")
                self.assertTrue(symbol.get("data-value"))
                for pin in symbol.findall(".//circle[@data-pin]"):
                    key = ref, pin.get("data-pin")
                    self.assertNotIn(key, pins)
                    pins[key] = pin.attrib["data-net"]
        placed = set(", ".join(re.findall(r'data-label="Refs">([^<]+)<', BOM)).split(", "))
        expected = placed | {"C4", "C5"} | {f"TP{i}" for i in range(1, 11)}
        self.assertEqual({r for r, _ in pins}, expected)
        self.assertEqual(len(pins), 322)
        self.assertEqual(list(pins.values()).count(""), 24)
        self.assertEqual(len(set(pins.values()) - {""}), 58)

    def test_media_complete_and_no_orphans(self):
        used = set(re.findall(r"/assets/images/pawpath/([\w.-]+)", ARTICLE + POST))
        on_disk = {p.name for p in MEDIA.iterdir()}
        self.assertEqual(used, on_disk)
        self.assertEqual(len(used), 6)
        for tag in re.findall(r"<img [^>]+>", ARTICLE):
            self.assertRegex(tag, r'alt="[^"]+"')
            self.assertRegex(tag, r'width="\d+"')
            self.assertRegex(tag, r'height="\d+"')

    def test_bom_all_39_lines_and_99_parts(self):
        rows = re.findall(r"<tr>", BOM)
        self.assertEqual(len(rows), 39)
        codes = re.findall(r"product-detail/(C\d+)\.html", BOM)
        self.assertEqual(len(codes), 39)
        self.assertEqual(len(set(codes)), 39)
        qtys = [int(q) for q in re.findall(r'data-label="Qty" class="n">(\d+)<', BOM)]
        self.assertEqual(sum(qtys), 99)
        groups = re.findall(r'data-label="Refs">([^<]+)<', BOM)
        self.assertEqual([len(g.split(", ")) for g in groups], qtys)
        refs = set(", ".join(groups).split(", "))
        self.assertEqual(len(refs), 99)
        self.assertTrue({"J5", "U7", "MK1", "U1"} <= refs)
        self.assertFalse({"C4", "C5"} & refs)

    def test_no_private_leaks(self):
        for text in (POST, PAGE, BOM):
            self.assertNotIn("/home/", text)
            self.assertNotIn("/run/media/", text)
            self.assertNotIn("github.com/MrBlahhhh/dog-tracker", text)  # private repo
            self.assertNotIn("logs.geekopolis.com/dogs", text)           # private household URL
            self.assertNotIn("DOG_TOKEN", text)
            self.assertNotIn("DOG_PASSWORD", text)


if __name__ == "__main__":
    unittest.main()

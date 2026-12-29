"""Check the Pawpath C6 Rev E1 article, dual BOMs, media, schematics, and privacy boundaries."""
import re
import unittest
from xml.etree import ElementTree as ET
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
POST = (SITE / "_posts/2026-12-28-pawpath-dog-tracker.md").read_text()
ARTICLE = (SITE / "_includes/pawpath-feature.html").read_text()
CIRCUITS = (SITE / "_includes/pawpath-schematics.html").read_text()
PAGE = ARTICLE.replace("{% include pawpath-schematics.html %}", CIRCUITS)
BOM_NIMH = (SITE / "_includes/pawpath-bom.html").read_text()
BOM_LIPO = (SITE / "_includes/pawpath-bom-lipo.html").read_text()
ART = (SITE / "_data/post_art.yml").read_text()
MEDIA = SITE / "assets/images/pawpath"


def parse_bom(html_text):
    rows = re.findall(r"<tr>", html_text)
    codes = re.findall(r"product-detail/(C\d+)\.html", html_text)
    qtys = [int(q) for q in re.findall(r'data-label="Qty" class="n">(\d+)<', html_text)]
    groups = re.findall(r'data-label="Refs">([^<]+)<', html_text)
    refs = set(", ".join(groups).split(", "))
    return rows, codes, qtys, groups, refs


class PawpathPost(unittest.TestCase):
    def test_metadata(self):
        self.assertIn("Pawpath C6", POST)
        self.assertIn("1S LiPo", POST)
        self.assertIn("{% include pawpath-feature.html %}", POST)
        self.assertIn("rev-e-collar.webp", POST)
        self.assertIn("pawpath-dog-tracker:", ART)
        self.assertTrue((MEDIA / "rev-e-collar.webp").is_file())

    def test_required_sections(self):
        for anchor in ("options", "power", "inside", "app", "schematic", "pcb", "parts"):
            self.assertIn(f'id="{anchor}"', PAGE)
        self.assertIn("{% include pawpath-bom.html %}", ARTICLE)
        self.assertIn("{% include pawpath-bom-lipo.html %}", ARTICLE)
        self.assertIn("$155.02 for five", ARTICLE)
        for anchor in re.findall(r'href="#([a-z]+)"', ARTICLE):
            self.assertEqual(PAGE.count(f'id="{anchor}"'), 1)

    def test_current_design_only(self):
        feature = POST + PAGE + BOM_NIMH + BOM_LIPO + ART.split("pawpath-dog-tracker:")[1].split("\n\n")[0]
        for obsolete in ("Rev B", "50 × 46", "ICM-42607", "assembly.mp4", "pawpath/cover.jpg", "$49"):
            self.assertNotIn(obsolete, feature)
        for current in (
            "Rev E1", "68 × 32", "SC7U22THTR", "ATGM336H-5N31", "38.1 mm", "paw-overview",
            "tray_lipo.stl", "MCP73831", "AP2112K-3.3", "603450", "803450", "dog-c6-lipo",
        ):
            self.assertIn(current, feature)
        self.assertIn('id="s-ble">', ARTICLE)
        for expected_days in ("20.1 days", "13.7", "14.3", "17.9", "9.8", "12.3"):
            self.assertIn(expected_days, ARTICLE)

    def test_function_drawings(self):
        self.assertIn("{% include pawpath-schematics.html %}", ARTICLE)
        self.assertNotIn("rev-e1-schematic.png", PAGE)
        sections = re.findall(r'<section class="sheet" id="paw-[^"]+">.*?</section>', CIRCUITS, re.S)
        self.assertEqual(len(sections), 14)
        targets = re.findall(r'<a class="ovlink" href="#([^"]+)"', sections[0])
        self.assertEqual(len(targets), 13)
        self.assertEqual(len(set(targets)), 13)
        self.assertIn("paw-lipo", targets)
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
        _, _, _, _, nimh_refs = parse_bom(BOM_NIMH)
        _, _, _, _, lipo_refs = parse_bom(BOM_LIPO)
        expected = nimh_refs | lipo_refs | {"C4", "C5"} | {f"TP{i}" for i in range(1, 12)}
        self.assertEqual({r for r, _ in pins}, expected)
        self.assertEqual(len(expected), 120)
        self.assertEqual(len(pins), 348)
        self.assertEqual(list(pins.values()).count(""), 27)
        self.assertEqual(len(set(pins.values()) - {""}), 62)

    def test_media_complete_and_no_orphans(self):
        used = set(re.findall(r"/assets/images/pawpath/([\w.-]+)", ARTICLE + POST))
        on_disk = {p.name for p in MEDIA.iterdir()}
        self.assertEqual(used, on_disk)
        self.assertEqual(len(used), 7)
        for tag in re.findall(r"<img [^>]+>", ARTICLE):
            self.assertRegex(tag, r'alt="[^"]+"')
            self.assertRegex(tag, r'width="\d+"')
            self.assertRegex(tag, r'height="\d+"')

    def test_dual_boms_and_mutual_exclusion(self):
        rows, codes, qtys, groups, nimh_refs = parse_bom(BOM_NIMH)
        self.assertEqual(len(rows), 40)
        self.assertEqual(len(codes), 40)
        self.assertEqual(len(set(codes)), 40)
        self.assertEqual(sum(qtys), 100)
        self.assertEqual([len(g.split(", ")) for g in groups], qtys)
        self.assertEqual(len(nimh_refs), 100)
        self.assertTrue({"J5", "U7", "MK1", "U1", "D5", "J2", "U10", "L1"} <= nimh_refs)
        self.assertFalse({"C4", "C5", "J3", "U12", "U13", "Q11"} & nimh_refs)

        l_rows, l_codes, l_qtys, l_groups, lipo_refs = parse_bom(BOM_LIPO)
        self.assertEqual(len(l_rows), 39)
        self.assertEqual(len(l_codes), 39)
        self.assertEqual(len(set(l_codes)), 39)
        self.assertEqual(sum(l_qtys), 99)
        self.assertEqual([len(g.split(", ")) for g in l_groups], l_qtys)
        self.assertEqual(len(lipo_refs), 99)
        self.assertTrue({"J5", "U7", "MK1", "U1", "D5", "J3", "U12", "R44", "C36", "C37", "U13", "Q11"} <= lipo_refs)
        self.assertFalse({"C4", "C5", "J2", "U10", "L1", "R26", "R27", "R39", "R40", "C33"} & lipo_refs)

        self.assertIn("C277898", codes)
        self.assertNotIn("C277905", codes)
        self.assertIn("C277905", l_codes)
        self.assertNotIn("C277898", l_codes)

    def test_no_private_leaks(self):
        for text in (POST, PAGE, BOM_NIMH, BOM_LIPO):
            self.assertNotIn("/home/", text)
            self.assertNotIn("/run/media/", text)
            self.assertNotIn("github.com/MrBlahhhh/dog-tracker", text)  # private repo
            self.assertNotIn("logs.geekopolis.com/dogs", text)           # private household URL
            self.assertNotIn("DOG_TOKEN", text)
            self.assertNotIn("DOG_PASSWORD", text)


if __name__ == "__main__":
    unittest.main()

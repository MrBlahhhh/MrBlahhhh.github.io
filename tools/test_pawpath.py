"""Check the Pawpath C6 Rev E1 article, BOM, media, and privacy boundaries."""
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
POST = (SITE / "_posts/2026-12-28-pawpath-dog-tracker.md").read_text()
ARTICLE = (SITE / "_includes/pawpath-feature.html").read_text()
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
            self.assertIn(f'id="{anchor}"', ARTICLE)
        self.assertIn("{% include pawpath-bom.html %}", ARTICLE)
        self.assertIn("$155.02 for five", ARTICLE)
        for anchor in re.findall(r'href="#([a-z]+)"', ARTICLE):
            self.assertEqual(ARTICLE.count(f'id="{anchor}"'), 1)

    def test_current_design_only(self):
        feature = POST + ARTICLE + BOM + ART.split("pawpath-dog-tracker:")[1].split("\n\n")[0]
        for obsolete in ("Rev B", "50 × 46", "ICM-42607", "assembly.mp4", "pawpath/cover.jpg", "$49"):
            self.assertNotIn(obsolete, feature)
        for current in ("Rev E1", "68 × 32", "SC7U22THTR", "ATGM336H-5N31", "38.1 mm", "rev-e1-schematic.png"):
            self.assertIn(current, feature)
        self.assertIn('id="s-ble">', ARTICLE)
        self.assertIn("20.1 days", ARTICLE)
        self.assertIn("13.7", ARTICLE)

    def test_media_complete_and_no_orphans(self):
        used = set(re.findall(r"/assets/images/pawpath/([\w.-]+)", ARTICLE + POST))
        on_disk = {p.name for p in MEDIA.iterdir()}
        self.assertEqual(used, on_disk)
        self.assertEqual(len(used), 7)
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
        for text in (POST, ARTICLE, BOM):
            self.assertNotIn("/home/", text)
            self.assertNotIn("/run/media/", text)
            self.assertNotIn("github.com/MrBlahhhh/dog-tracker", text)  # private repo
            self.assertNotIn("logs.geekopolis.com/dogs", text)           # private household URL
            self.assertNotIn("DOG_TOKEN", text)
            self.assertNotIn("DOG_PASSWORD", text)


if __name__ == "__main__":
    unittest.main()

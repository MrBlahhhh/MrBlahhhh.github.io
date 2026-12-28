"""Check the Pawpath C6 Rev B article, BOM, media, and privacy boundaries."""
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
        self.assertIn("cover.jpg", POST)
        self.assertIn("pawpath-dog-tracker:", ART)
        self.assertTrue((MEDIA / "cover.jpg").is_file())

    def test_required_sections(self):
        for anchor in ("nimh", "new", "power", "how", "inside", "app", "schematic", "pcb", "parts", "verified"):
            self.assertIn(f'id="{anchor}"', ARTICLE)
        self.assertIn("{% include pawpath-bom.html %}", ARTICLE)
        self.assertIn("board-film.html", ARTICLE)

    def test_media_complete_and_no_orphans(self):
        used = set(re.findall(r"/assets/images/pawpath/([\w.-]+)", ARTICLE + POST))
        on_disk = {p.name for p in MEDIA.iterdir()}
        self.assertEqual(used, on_disk)
        self.assertGreaterEqual(len(used), 15)
        for tag in re.findall(r"<img [^>]+>", ARTICLE):
            self.assertRegex(tag, r'alt="[^"]+"')
            self.assertRegex(tag, r'width="\d+"')
            self.assertRegex(tag, r'height="\d+"')

    def test_bom_all_38_lines_and_88_parts(self):
        rows = re.findall(r"<tr>", BOM)
        self.assertEqual(len(rows), 38)
        codes = re.findall(r"product-detail/(C\d+)\.html", BOM)
        self.assertEqual(len(codes), 38)
        self.assertEqual(len(set(codes)), 38)
        qtys = [int(q) for q in re.findall(r'data-label="Qty" class="n">(\d+)<', BOM)]
        self.assertEqual(sum(qtys), 88)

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

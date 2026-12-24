"""Check the Student IMSA Adaptor article and its media without private inputs."""
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
POST = (SITE / "_posts/2026-12-23-student-imsa-adaptor.md").read_text()
ARTICLE = (SITE / "_includes/student-imsa-adaptor-feature.html").read_text()
SCHEMATIC = (SITE / "_includes/student-imsa-schematics.html").read_text()
BOM = (SITE / "_includes/student-imsa-bom.html").read_text()
MEDIA = SITE / "assets/images/student-imsa-adaptor"


class StudentImsa(unittest.TestCase):
    def test_metadata(self):
        self.assertIn("Student IMSA Adaptor", POST)
        self.assertIn("{% include student-imsa-adaptor-feature.html %}", POST)
        self.assertIn("cover.jpg", POST)
        self.assertTrue((MEDIA / "cover.jpg").is_file())

    def test_required_sections(self):
        for anchor in ("new", "loud", "how", "update", "inside", "schematic", "pcb", "parts", "verified"):
            self.assertIn(f'id="{anchor}"', ARTICLE)
        self.assertIn("{% include student-imsa-bom.html %}", ARTICLE)
        self.assertIn("{% include student-imsa-schematics.html %}", ARTICLE)
        self.assertIn("board-film.html", ARTICLE)

    def test_schematic_has_every_part_once(self):
        sheets = re.findall(r'<section class="sheet" id="(sch-[^"]+)">.*?<span class="refs">([^<]*)</span>', SCHEMATIC, re.S)
        self.assertEqual(len(sheets), 9)            # the overview and eight sheets
        refs = []
        for _, text in sheets[1:]:
            for item in text.split(" · "):
                first, _, last = item.partition("–")
                kind, low = re.fullmatch(r"([A-Z]+)(\d+)", first).groups()
                high = last[len(kind):] if last else low
                refs += [f"{kind}{n}" for n in range(int(low), int(high) + 1)]
        self.assertEqual(len(refs), 163)
        self.assertEqual(len(set(refs)), 163)
        placed = {r for cell in re.findall(r'data-label="Refs">([^<]*)<', BOM) for r in re.split(r",\s*", cell)}
        self.assertEqual(len(placed), 155)
        self.assertLessEqual(placed, set(refs))
        ids = {sheet for sheet, _ in sheets}
        self.assertLessEqual(set(re.findall(r'href="#(sch-[^"]+)"', SCHEMATIC)), ids)

    def test_media(self):
        used = set(re.findall(r"/assets/images/student-imsa-adaptor/([\w.-]+)", ARTICLE + POST))
        self.assertGreater(len(used), 20)
        self.assertEqual(used, {p.name for p in MEDIA.iterdir()})

    def test_parts_are_all_mapped(self):
        rows = re.findall(r"<tr>", BOM)
        self.assertEqual(len(rows), 62)
        codes = re.findall(r'product-detail/(C\d+)\.html', BOM)
        self.assertEqual(len(codes), 62)
        self.assertEqual(len(set(codes)), 62)

    def test_no_private_paths(self):
        for text in (POST, ARTICLE, BOM, SCHEMATIC):
            self.assertNotIn("/home/", text)
            self.assertNotIn("/run/media/", text)
            self.assertNotIn("github.com/MrBlahhhh/student-imsa-adaptor", text)  # that repo is private


if __name__ == "__main__":
    unittest.main()

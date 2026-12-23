"""Check the Student IMSA Adaptor article and its media without private inputs."""
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
POST = (SITE / "_posts/2026-12-23-student-imsa-adaptor.md").read_text()
ARTICLE = (SITE / "_includes/student-imsa-adaptor-feature.html").read_text()
BOM = (SITE / "_includes/student-imsa-bom.html").read_text()
MEDIA = SITE / "assets/images/student-imsa-adaptor"


class StudentImsa(unittest.TestCase):
    def test_metadata(self):
        self.assertIn("Student IMSA Adaptor", POST)
        self.assertIn("{% include student-imsa-adaptor-feature.html %}", POST)
        self.assertIn("cover.jpg", POST)
        self.assertTrue((MEDIA / "cover.jpg").is_file())

    def test_required_sections(self):
        for anchor in ("how", "schematic", "parts", "verified"):
            self.assertIn(f'id="{anchor}"', ARTICLE)
        self.assertIn("{% include student-imsa-bom.html %}", ARTICLE)
        self.assertIn("board-film.html", ARTICLE)

    def test_all_six_schematic_pages(self):
        for page in range(1, 7):
            self.assertIn(f"schematic-0{page}.png", ARTICLE)
            self.assertTrue((MEDIA / f"schematic-0{page}.png").is_file())

    def test_media(self):
        for name in ("assembled.png", "attachment.png", "exploded.png",
                     "interfaces.png", "board-top.png", "board-bottom.png",
                     "film-poster.jpg", "assembly.mp4"):
            self.assertTrue((MEDIA / name).is_file(), name)

    def test_parts_are_all_mapped(self):
        rows = re.findall(r"<tr>", BOM)
        self.assertEqual(len(rows), 58)
        codes = re.findall(r'product-detail/(C\d+)\.html', BOM)
        self.assertEqual(len(codes), 58)
        self.assertEqual(len(set(codes)), 58)

    def test_no_private_paths(self):
        for text in (POST, ARTICLE, BOM):
            self.assertNotIn("/home/", text)
            self.assertNotIn("/run/media/", text)


if __name__ == "__main__":
    unittest.main()

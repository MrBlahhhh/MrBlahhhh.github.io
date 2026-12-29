"""Check the headset post using the public files alone."""
import re
import unittest
from pathlib import Path
from xml.etree import ElementTree


SITE = Path(__file__).resolve().parents[1]
MEDIA = SITE / "assets/images/helmet-headset"
POST = (SITE / "_posts/2026-12-22-helmet-headset.md").read_text()
FEATURE = (SITE / "_includes/helmet-headset-feature.html").read_text()
CIRCUITS = (SITE / "_includes/helmet-headset-schematics.html").read_text()
BOM = (SITE / "_includes/helmet-headset-bom.html").read_text()
PAGE = POST + FEATURE + CIRCUITS + BOM


class HelmetHeadset(unittest.TestCase):
    def test_current_design(self):
        art = (SITE / "_data/post_art.yml").read_text().split("helmet-headset:\n")[1]
        art = re.split(r"\n\S", art, maxsplit=1)[0]
        self.assertIn("helmet-headset/snap.webp", art)
        self.assertEqual(POST.count("helmet-headset/snap.webp"), 2)
        for name in ("feature", "schematics", "bom"):
            self.assertIn("{% include helmet-headset-" + name + ".html %}", POST + FEATURE)
        self.assertIn("Rev C4", FEATURE)
        self.assertIn("Dock C", FEATURE)
        for obsolete in ("Compact D", "compact-d", "RF4", "assembly.mp4", "VSYS-fed",
                         "C968586", "github.com/MrBlahhhh/helmet-headset", "/home/"):
            self.assertNotIn(obsolete, PAGE + art)

    def test_media(self):
        referenced = set(re.findall(r'/assets/images/helmet-headset/([\w./-]+)', PAGE))
        self.assertEqual(referenced, {p.relative_to(MEDIA).as_posix()
                                      for p in MEDIA.rglob("*") if p.is_file()})
        for image in re.findall(r"<img [^>]+>", PAGE):
            self.assertRegex(image, r'alt="[^"]+"')
            self.assertRegex(image, r'width="\d+" height="\d+"')

    def test_navigation_and_sheets(self):
        ids = re.findall(r' id="([^"]+)"', PAGE)
        self.assertEqual(len(ids), len(set(ids)))
        for target in re.findall(r'href="#([^"]+)"', PAGE):
            self.assertIn(target, ids)
        names = re.findall(r'<a href="#sch-(\w+)" aria-label="Jump to sheet', CIRCUITS)
        self.assertEqual(names, ["power", "radio", "codec", "audio", "stereo", "dock"])
        for name in names:
            self.assertIn(f'/sheets/{name}.svg', CIRCUITS)
            tree = ElementTree.parse(MEDIA / "sheets" / (name + ".svg"))
            if name != "dock":
                self.assertIn("Rev C4", tree.findtext("{*}title"))

    def test_assembly_list(self):
        rows = re.findall(r'data-label="Refs">([^<]+)</td><td data-label="Qty" class="n">(\d+)<', BOM)
        codes = re.findall(r'product-detail/(C\d+)\.html', BOM)
        self.assertEqual((len(rows), len(codes), len(set(codes))), (67, 67, 64))
        refs = []
        for group, count in rows:
            parts = group.split(", ")
            self.assertEqual(len(parts), int(count))
            refs.extend(parts)
        self.assertEqual((len(refs), len(set(refs))), (207, 207))
        self.assertTrue({"R137", "R138", "C347", "SW4", "F102"} <= set(refs))
        self.assertIn("C18208922", codes)


if __name__ == "__main__":
    unittest.main()

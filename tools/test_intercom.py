"""Check the published article without any private build inputs."""
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
POST = (SITE / "_posts/2026-12-15-track-intercom.md").read_text()
ARTICLE = (SITE / "_includes/track-intercom-feature.html").read_text()


class Markup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.feed(ARTICLE)
        self.close()

    def handle_starttag(self, name, attrs):
        self.tags.append((name, dict(attrs)))


class Intercom(unittest.TestCase):
    def test_metadata(self):
        self.assertIn("E2V", POST)
        self.assertIn("{% include track-intercom-feature.html %}", POST)
        self.assertIn("cover.jpg", POST)
        self.assertTrue((SITE/"assets/images/track-intercom/cover.jpg").is_file())

    def test_navigation(self):
        tags = Markup().tags
        ids = [a["id"] for _,a in tags if "id" in a]
        self.assertEqual(len(ids),len(set(ids)))
        sections = [a["id"] for t,a in tags if t == "section"]
        self.assertEqual(sections, "board audio headsets power rf app status sources".split())
        jumps = [a["href"][1:] for t,a in tags if t=="a" and a["href"].startswith("#")]
        self.assertEqual(jumps, sections[:-1])
        self.assertIn("rf-results",ids)

    def test_images(self):
        tags = Markup().tags
        images = [a for t,a in tags if t=="img"]
        expected = {"e2v-angle.webp","e2v-top.webp","e2v-bottom.webp","app-seats.jpg"}
        self.assertEqual({Path(i["src"]).name for i in images},expected)
        for i in images:
            self.assertTrue((SITE / i["src"].lstrip("/")).is_file())
            self.assertIn(i["src"],[a["href"] for t,a in tags if t=="a"])
            self.assertTrue(i["alt"] and int(i["width"])>0 and int(i["height"])>0)

    def test_evidence(self):
        for word in ("E2V","KiCad rendering","demo data","December 16","14 Ω","6.9 Ω",
                     "3.6 Ω","TPS63802","MAX823S","MAX98306","3.38 V","40.7 °C",
                     "3.107 V","3.497 V","107 mV","69.8 °C","162 simulated","277 placements"):
            self.assertIn(word,ARTICLE)
        self.assertNotRegex(POST+ARTICLE,r"Rev [A-D]\b|Rev E(?!2V)|\.mp4|\.kicad|/home/|\.zip|\{PART:|<!--IMAGE:|\$\d")


if __name__=="__main__":
    unittest.main()

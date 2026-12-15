"""Keep Rev A part links, assembly counts and the public schematics in sync."""
from collections import Counter
import json
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree

SITE = Path(__file__).resolve().parents[1]
DRAWINGS = SITE / "assets/images/track-intercom/sheets"
DATA = json.loads((SITE / "_data/intercom.json").read_text(encoding="utf-8"))


class IntercomTest(unittest.TestCase):
    def test_parts_and_drawings(self):
        locations = {}
        counts = Counter()
        self.assertEqual(len(DATA["sheets"]), 5)
        for sheet in DATA["sheets"]:
            name = sheet["id"]
            xml = ElementTree.parse(DRAWINGS / (name + ".svg"))
            drawn = [e.attrib["data-ref"] for e in xml.iter() if "data-ref" in e.attrib]
            listed = []
            for item in sheet["items"]:
                fitted = item["fit"] in ("Hand fit", "SMT")
                self.assertEqual(item["qty"], len(item["refs"]) if fitted else 0)
                for ref in item["refs"]:
                    self.assertNotIn(ref, locations)
                    listed.append(ref)
                    locations[ref] = (name, item["mpn"])
                    counts[item["fit"]] += 1
                    if fitted:
                        counts[item["side"]] += 1
            self.assertCountEqual(drawn, listed, name)
            self.assertEqual(sum(i["qty"] for i in sheet["items"]), sheet["count"])
        self.assertEqual(counts, {"SMT": 174, "Hand fit": 6, "Test pad": 7,
                                  "Leave empty": 5, "Electronics": 167, "Controls": 13})
        self.assertCountEqual([c["ref"] for c in DATA["chips"]],
                              [r for r in locations if r.startswith(("U", "X"))])
        for chip in DATA["chips"]:
            self.assertTrue(chip["mpn"])
            self.assertEqual(locations[chip["ref"]], (chip["sheet"], chip["mpn"]))
        template = (SITE / "_includes/track-intercom-review.html").read_text(encoding="utf-8")
        for tag in re.findall(r'<a [^>]*data-ref="[A-Z]+[0-9]+"[^>]*>', template):
            ref = re.search(r'data-ref="([^"]+)"', tag)[1]
            self.assertIn(f'href="#sch-{locations[ref][0]}"', tag)

    def test_standalone_drawings(self):
        self.assertEqual(len(list(DRAWINGS.glob("*.svg"))), 6)
        for path in DRAWINGS.glob("*.svg"):
            for el in ElementTree.parse(path).iter():
                self.assertNotIn(el.tag.split("}")[-1], ("script", "foreignObject", "image"))
                for key, value in el.attrib.items():
                    self.assertFalse(key.lower().startswith("on"))
                    if key.split("}")[-1] == "href":
                        self.assertTrue(value.startswith("#"))

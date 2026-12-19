"""Keep the track intercom page, its images and its wording in step."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

SITE = Path(__file__).resolve().parents[1]
PAGE = SITE / "_includes/track-intercom-feature.html"
POST = SITE / "_posts/2026-12-15-track-intercom.md"
IMAGES = SITE / "assets/images/track-intercom"

# Sections written but held back until their hardware is drawn for this board. Switch one on here and in
# the page build at the same time; it adds its h2, its jump link, and whatever images and in-page links it
# brings, which go into IMAGE_COUNT and LOCAL_LINKS below.
CASE = False   # the case, between power and headsets
FILM = False   # the assembly film, after setup

SECTIONS = (["box", "flow", "screen", "audio", "chips", "schematics", "board", "power"] + ["case"] * CASE +
            ["headsets", "breakaway", "setup"] + ["film"] * FILM + ["app", "status", "sources"])
LOCAL_LINKS = 45 + CASE + FILM   # jump links, schematic overview and sheet links
IMAGE_COUNT = 16
DIAGRAMS = {"routing": 2, "flow": 2, "screen": 1, "signal": 2, "power": 2, "pins": 2}
# Earlier-design parts and words the page doesn't use. The page shows the Rev C board only.
BANNED = ["OLED", "OPA1622", "TPS65133", "TB5M", "mini-XLR", "STM32", "CC2564", "Rev A", "Rev B",
          "MAX17048", "Adafruit", "looking through the board",
          # phone-band figures modelled on the earlier copper, until the rerun on this board lands
          "56.8 dB", "51.7 dB", "51.2 dB", "59.6 dB", "15.6 dB", "10.3 dB",
          "full stop", "—",
          "furthermore", "moreover", "therefore", "additionally", "in addition", "consequently",
          "tapestry", "testament", "ecosystem", "pivotal", "elevate", "seamless", "beacon", "delve"]
# No script names, project folder names or repo links.
PRIVATE = [r"\b\w+\.py\b", r"\bRev-[A-Z]-\w+", r"github\.com/"]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.hrefs, self.imgs, self.h2, self.svgs, self.figs = [], [], [], [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        if tag == "img":
            self.imgs.append(a)
        if tag == "h2":
            self.h2.append(a.get("id"))
        if tag == "svg":
            self.svgs.append(a.get("class"))
        if tag == "figure" and a.get("id", "").startswith("dg-"):
            self.figs.append(a["id"][3:])


class IntercomTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = PAGE.read_text(encoding="utf-8")
        cls.page = Page()
        cls.page.feed(cls.html)

    def test_sections_in_order(self):
        self.assertEqual(self.page.h2, SECTIONS)

    def test_anchors_resolve(self):
        ids = set(self.page.ids)
        self.assertEqual(len(ids), len(self.page.ids), "duplicate ids")
        local = [h[1:] for h in self.page.hrefs if h.startswith("#")]
        self.assertEqual(len(local), LOCAL_LINKS)
        for target in local:
            self.assertIn(target, ids)

    def test_diagrams(self):
        self.assertEqual(self.page.figs, list(DIAGRAMS))
        dg_svgs = [c for c in self.page.svgs if c in ("wide", "tall", "one")]
        self.assertEqual(len(dg_svgs), sum(DIAGRAMS.values()))
        for name, count in DIAGRAMS.items():
            block = re.search(rf'<figure class="dg" id="dg-{name}">(.*?)</figure>', self.html, re.S)[1]
            self.assertEqual(block.count("<svg"), count, name)
            self.assertNotIn("<image", block)
            self.assertNotIn("<script", block)

    def test_images_exist_and_none_orphaned(self):
        used = set()
        for img in self.page.imgs:
            src = img["src"]
            self.assertTrue(src.startswith("/assets/images/track-intercom/"), src)
            self.assertTrue((SITE / src.lstrip("/")).is_file(), src)
            self.assertTrue(img.get("alt"), src)
            self.assertTrue(img.get("width") and img.get("height"), src)
            used.add(Path(src).name)
        self.assertEqual(len(self.page.imgs), IMAGE_COUNT)
        if not CASE:
            self.assertFalse([i for i in self.page.imgs if "/case-" in i["src"]], "case renders while CASE is off")
        for href in self.page.hrefs:
            if href.startswith("/assets/"):
                self.assertTrue((SITE / href.lstrip("/")).is_file(), href)
        post = POST.read_text(encoding="utf-8")
        cover = re.search(r"^cover: (\S+)", post, re.M)[1]
        self.assertTrue((SITE / cover.lstrip("/")).is_file())
        used.add(Path(cover).name)
        on_disk = {p.name for p in IMAGES.iterdir()}
        self.assertEqual(on_disk, used, "unused or missing intercom images")

    def test_demo_and_mockup_captions(self):
        apps = re.findall(r'<figure>\s*<a href="/assets/images/track-intercom/app-.*?</figure>', self.html, re.S)
        self.assertEqual(len(apps), 4)
        for fig in apps:
            self.assertIn("Demo data", fig)
        screens = re.findall(r'<figure[^>]*>\s*<a href="/assets/images/track-intercom/screen-.*?</figure>', self.html, re.S)
        self.assertEqual(len(screens), 4)
        for fig in screens:
            self.assertRegex(fig, r"[Mm]ockup")

    def test_wording(self):
        text = self.html + POST.read_text(encoding="utf-8")
        for word in BANNED:
            self.assertNotIn(word.lower(), text.lower(), word)
        for pattern in PRIVATE:
            self.assertNotRegex(text, pattern)
        self.assertNotRegex(text, r"\$\d")


if __name__ == "__main__":
    unittest.main()

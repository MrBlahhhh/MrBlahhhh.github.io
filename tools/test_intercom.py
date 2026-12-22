"""Keep the track intercom page, its images and its wording in step."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

SITE = Path(__file__).resolve().parents[1]
PAGE = SITE / "_includes/track-intercom-feature.html"
POST = SITE / "_posts/2026-12-15-track-intercom.md"
IMAGES = SITE / "assets/images/track-intercom"

FILM = True
SECTIONS = (["e2"] + ["film"] * FILM + ["box", "flow", "screen", "audio", "compare", "chips", "parts", "schematics",
             "board", "power", "case", "headsets", "breakaway", "setup", "app", "status", "sources"])
LOCAL_LINKS = 52 + FILM
IMAGE_COUNT = 24
DIAGRAMS = {"flow": 2, "screen": 1, "signal": 2, "power": 2, "pins": 2}
# Earlier-design parts and words the page doesn't use. The page shows the Rev D board only.
BANNED = ["Rev C", "CP2102", "12.288 MHz", "X201", "behind the battery hatch", "being rerun", "OLED", "OPA1622", "TPS65133", "TB5M", "mini-XLR", "STM32", "CC2564", "Rev A", "Rev B",
          "MAX17048", "Adafruit", "looking through the board",
          # phone-band figures modelled on the earlier copper, superseded by this board
          "56.8 dB", "51.7 dB", "51.2 dB", "59.6 dB", "15.6 dB", "10.3 dB",
          # removed use cases: no Garmin/phone audio or lap calls, no Chaser Bluetooth
          "Garmin", "Catalyst", "lap time", "lap call", "Track Encoder", "callout",
          "Chaser", "A2DP", "HFP", "wireless helmet", "phone audio", "Classic Bluetooth", "ST5K",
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
        self.assertEqual(len(screens), 2)
        for fig in screens:
            self.assertRegex(fig, r"[Mm]ockup")

    def test_rev_e2(self):
        self.assertEqual(self.html.count('<section class="sheet"'), 16)
        for term in ('Rev E2', 'TPS63802DLAR', 'MAX823SEUK+T', '2e8fc679', 'SW6', 'SW7', 'TJ-120', 'MAG toward USB-C', 'IMSA toward USB-C',
                     'CH340K', '100 kHz', 'MAX98306ETD+T', '277 parts', '871 pins', '803 pins',
                     'TPS61023DRLR', '103JT-025', 'D2F-01F-D3', '3.072 MHz', 'µV per V/m'):
            self.assertIn(term, self.html, term)
        bom = self.html.split('<details class="it-bom"',1)[1].split('</details>',1)[0]
        self.assertEqual(len(set(re.findall(r'data-label="LCSC">(C[0-9]+)<',bom))),94)
        self.assertEqual(sum(map(int,re.findall(r'data-label="Qty">([0-9]+)<',bom))),277)
        refs = [r.strip() for group in re.findall(r'data-label="References">([^<]+)<',bom)
                for r in group.split(',')]
        self.assertEqual(len(refs),len(set(refs)))
        self.assertEqual(len(refs),277)
        self.assertFalse(set(refs) & {'C109','C116','J2','C326','C336','R327','R337'})
        self.assertTrue({'RV1','RV2','J101','SW6','SW7','BT1','J102','J301','J302','J303','J304'} <= set(refs))
        self.assertEqual(self.html.count('<video '),int(FILM))
        if FILM:
            url = "https://logs.geekopolis.com/blog/track-intercom/assembly-4fa06d4f.mp4"
            self.assertIn(f'<source src="{url}" type="video/mp4">', self.html)
            self.assertIn(url, self.page.hrefs)
            self.assertIn("#film", self.page.hrefs)
            self.assertIn('poster="/assets/images/track-intercom/cover.jpg"', self.html)
        self.assertEqual(self.html.count('data-label="GHz"'),18)

    def test_comparison(self):
        section = self.html.split('<section class="it-compare" aria-labelledby="compare">',1)[1].split('</section>',1)[0]
        self.assertIn('href="#compare"',self.html)
        self.assertEqual(section.count('<table>'),2)
        for term in ("Rev C", "Rev D", "Rev E1", "Rev E2", "CH340K", "CP2102N", "ESP32-MINI-1U",
                     "BLE", "$490.95", "$98.19", "$100.78", "$32.41",
                     "$533.15", "$106.63", "$139.04", "estimate"):
            self.assertIn(term, section)
        self.assertEqual(section.count('data-label="Board each"'),4)
        self.assertEqual(section.count('data-label="Rev E1/E2"'),7)
        self.assertEqual(self.html.count('class="it-compare"'),1)

    def test_wording(self):
        text = self.html + POST.read_text(encoding="utf-8")
        # Costs and earlier/future hardware belong only in the comparison.
        current = re.sub(r'<section class="it-compare" aria-labelledby="compare">.*?</section>', '', text, flags=re.S)
        for word in BANNED + ["Rev E1"]:
            haystack = current if word in ("Rev C", "CP2102", "Rev E1") else text
            self.assertNotIn(word.lower(), haystack.lower(), word)
        for pattern in PRIVATE:
            self.assertNotRegex(text, pattern)
        self.assertNotRegex(current, r"\$\d")


if __name__ == "__main__":
    unittest.main()

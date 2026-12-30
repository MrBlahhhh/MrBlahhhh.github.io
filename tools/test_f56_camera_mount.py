"""Check the downloadable print pair and its two interactive previews offline."""
import hashlib
import json
import re
import struct
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "assets/images/f56-camera-mount"
FILES = ROOT / "assets/downloads/f56-camera-mount"
ARTICLE = (ROOT / "_includes/f56-camera-mount.html").read_text()
SCRIPT = (ROOT / "assets/f56-camera-mount.js").read_text()


class CameraMount(unittest.TestCase):
    def test_print_pair(self):
        # Full-resolution meshes from the same print job, before display simplification.
        pair = {
            "F56-Open-X-windshield-arm.stl": "e4e9dc51b8053b03204f3dcb53f12343c2e62c48cc186ead943daeebfe9932c4",
            "F56-two-tab-camera-holder.stl": "a89722337f1cf89ea7ae26b97e2e4a0dd09e7b512a2eb5c2a8448a4a09d514f8",
        }
        bundle = "F56-Open-X-camera-mount.zip"
        links = re.findall(r'href="/assets/downloads/f56-camera-mount/([^"]+)" download', ARTICLE)
        self.assertCountEqual(links, [*pair, bundle])
        with zipfile.ZipFile(FILES / bundle) as archive:
            self.assertCountEqual(archive.namelist(), pair.keys())
            for name, digest in pair.items():
                stl = (FILES / name).read_bytes()
                self.assertEqual(hashlib.sha256(stl).hexdigest(), digest)
                self.assertEqual(hashlib.sha256(archive.read(name)).hexdigest(), digest)

    def test_replay(self):
        rows = json.loads(re.search(r"const frames = (\[.*?\]);", SCRIPT, re.S)[1])
        self.assertIn(f'max="{len(rows) - 1}"', ARTICLE)
        self.assertEqual(rows[0][3:], [0, 0, 0])
        self.assertEqual(rows[4][3:], [4.5, 3.36, 15.36])
        self.assertEqual(rows[-1][3:], [2.4, 2.4, 19.46])
        images = [(MEDIA / f"step-{i:02}.webp").read_bytes() for i in range(len(rows))]
        self.assertEqual(len(set(images)), 11)
        for image in images:
            self.assertEqual(image[8:12], b"WEBP")

    def test_preview_has_two_meshes(self):
        model = (MEDIA / "assembly.bin").read_bytes()
        offset = 0
        for _ in range(2):
            vertices, faces = struct.unpack_from("<II", model, offset)
            offset += 8 + 6 * vertices
            indices = struct.unpack_from(f"<{3 * faces}H", model, offset)
            self.assertLess(max(indices), vertices)
            offset += 6 * faces
        self.assertEqual(offset, len(model))


if __name__ == "__main__":
    unittest.main()

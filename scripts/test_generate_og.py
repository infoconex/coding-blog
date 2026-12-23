"""Tests for social-card text and PNG rendering."""

from datetime import date
from pathlib import Path
import shutil
import struct
import tempfile
import unittest
import xml.etree.ElementTree as ET

from generate_og import card_svg, render_card, wrap_title


class SocialCardTests(unittest.TestCase):
    def test_svg_escapes_article_text(self):
        svg = card_svg(
            title='A < B & "C"',
            published=date(2026, 12, 22),
            topic="Research & Systems",
            theme="unknown",
        )
        root = ET.fromstring(svg)
        self.assertEqual(root.attrib["width"], "1200")
        self.assertIn('A < B & "C"', "".join(root.itertext()))
        self.assertIn("RESEARCH & SYSTEMS", "".join(root.itertext()))

    def test_long_titles_fit_the_line_limit(self):
        lines = wrap_title("A very long title " * 30, 62)
        self.assertLessEqual(len(lines), 4)
        self.assertTrue(lines[-1].endswith("…"))

    @unittest.skipUnless(shutil.which("rsvg-convert"), "SVG renderer unavailable")
    def test_renderer_produces_expected_png(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "card.png"
            render_card(
                title="AI and Cryptography",
                published=date(2026, 12, 22),
                topic="Security",
                theme="neo-industrial",
                output=output,
            )
            header = output.read_bytes()[:24]
            self.assertEqual(header[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(struct.unpack(">II", header[16:24]), (1200, 630))


if __name__ == "__main__":
    unittest.main()

import html
import re
import struct
import unittest
from pathlib import Path

import yaml

import build as portfolio_build


ROOT = Path(__file__).resolve().parents[1]


class PortfolioBuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.content_text = (ROOT / "content.yaml").read_text(encoding="utf-8")
        cls.config = yaml.safe_load(cls.content_text)
        css = (ROOT / "style.template.css").read_text(encoding="utf-8")
        cls.html = portfolio_build.build(cls.config, css)

    def test_build_renders_flagships_before_archive_and_profile_is_collapsed(self):
        self.assertLess(self.html.index('id="flagships"'), self.html.index('id="projects"'))
        self.assertEqual(self.html.count('class="flagship-card"'), 3)
        self.assertEqual(self.html.count('class="metric-card"'), 4)
        self.assertIn('<details class="profile-drawer">', self.html)
        self.assertIn('<summary><span>profile.json</span>', self.html)
        self.assertNotIn('<details class="profile-drawer" open', self.html)

    def test_flagship_evidence_and_writing_index_render(self):
        decoded = html.unescape(self.html)
        for evidence in (
            "8+ Years · Teams of 4–7", "43.7% · dense", "85.0% · hybrid + rerank", "49.5%", "90.0%",
            "43.75% · dense", "72.92% · hybrid + rerank", "0.70 s · hybrid",
            "1.46 s · with rerank", "~$0.0007 / answer", "Bounded outputs",
            "Stable error codes", "Explicit handling", "Parity checks",
            "Supported | Unsupported | Needs review", "date_check: flagged",
            "unknown_column", "missing_values", "id=\"writing\"",
            "Writing & Technical Notes", "Read the blog index",
        ):
            self.assertIn(evidence, decoded)

    def test_accessible_filters_and_mobile_table_labels_remain(self):
        self.assertIn('role="group" aria-label="Filter projects by category"', self.html)
        self.assertIn('aria-live="polite"', self.html)
        self.assertIn('id="projectsTable"', self.html)
        self.assertIn('@media (max-width: 768px)', self.html)
        self.assertIn('#projectsTable tbody td::before', self.html)
        self.assertIn('#projectsTable tbody tr.is-hidden { display: none; }', self.html)
        self.assertGreaterEqual(self.html.count('<td data-label="'), 21)

    def test_actions_and_social_metadata_render(self):
        for href in (
            "https://www.linkedin.com/in/suriyadeepanr/",
            "https://github.com/suriyadeepan",
            "https://scholar.google.com/citations?user=oKeMQ2UAAAAJ&hl=en",
            "https://suriyadeepan.github.io",
            "https://suriyadeepan.github.io/portfolio/",
        ):
            self.assertIn(href, html.unescape(self.html))
        self.assertIn('property="og:type" content="website"', self.html)
        self.assertIn('name="twitter:card" content="summary_large_image"', self.html)
        self.assertIn('property="og:image" content="https://suriyadeepan.github.io/portfolio/images/social.png"', self.html)
        self.assertEqual(self.html.count('class="action-bar '), 2)
        self.assertIn('class="tag">Published Research</span>', self.html)
        png = (ROOT / "images/social.png").read_bytes()
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", png[16:24]), (2400, 1260))

    def test_facts_and_repository_links_are_current(self):
        self.assertIn("8+ years", self.content_text)
        self.assertNotRegex(self.content_text + self.html, re.compile(r"\b9\s+years\b", re.I))
        self.assertIn('"experience_years": "8+"', html.unescape(self.html))
        self.assertIn("Feb – Sep 2023", self.content_text)
        self.assertIn("https://github.com/suriyadeepan/nse-rag", self.html)
        self.assertIn("https://github.com/suriyadeepan/nse-mcp", self.html)
        self.assertIn("https://github.com/suriyadeepan/speckit-lite", self.html)
        self.assertNotIn("suriya" + ".app", self.content_text + self.html)

    def test_portfolio_outputs_do_not_contain_contact_data(self):
        email = re.compile(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", re.I)
        phone = re.compile(r"(?<!\w)\+?\d{1,3}[ .-]\(?\d{2,4}\)?[ .-]\d{3,4}[ .-]\d{3,4}(?!\w)")
        for value in (self.content_text, self.html):
            self.assertIsNone(email.search(value))
            self.assertIsNone(phone.search(value))

    def test_theme_text_tokens_remain_legible_in_both_palettes(self):
        def luminance(color):
            channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
            linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4 for value in channels]
            return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]

        def contrast(first, second):
            high, low = sorted((luminance(first), luminance(second)), reverse=True)
            return (high + 0.05) / (low + 0.05)

        for mode in ("light", "dark"):
            palette = self.config["theme"][mode]
            for token in ("ink-1", "ink-2", "ink-3", "link"):
                self.assertGreaterEqual(contrast(palette[token], palette["bg"]), 4.5, (mode, token))

        css = (ROOT / "style.template.css").read_text(encoding="utf-8")
        for selector in (".flagship-card", ".flow-step", ".profile-drawer", "#projectsTable tbody td::before"):
            self.assertIn(selector, css)
        self.assertIn("border-radius: 0", css)
        self.assertIn('@media (max-width: 768px)', css)


if __name__ == "__main__":
    unittest.main()

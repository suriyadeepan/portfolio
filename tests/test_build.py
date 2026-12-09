import html
import re
import struct
import unittest
from copy import deepcopy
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
            "1.46 s · with rerank", "~$0.0007 / answer", "24 labeled queries",
            "stable analytics error codes",
            "Excl. rerank & hosting", "Python ≥3.15 project; Lambda image uses Python 3.14",
            "DuckDB over S3-partitioned Parquet; IST sessions", "Terraform · Lambda · Function URL · IAM · CloudWatch",
            "pytest · local/remote parity checks", "Needs review", "cbe480f0ca976c14",
            "June 06, 2026", "November 21, 2026", "date_check:", "flagged: true",
            "posted_date", "posted_at", "Repository MCP test response",
            '"indicator_status": {"SMA": "no_data"}', '"returned_count": 0', "id=\"writing\"",
            "Writing & Technical Notes", "Read the blog index",
        ):
            self.assertIn(evidence, decoded)
        self.assertNotIn("[claim text]", self.html)
        self.assertNotIn("<grounded_table>", self.html)

    def test_flagship_renderer_supports_metric_and_spec_tables(self):
        mcp = self.config["flagship_projects"][2]
        rendered_specs = portfolio_build.render_flagship(mcp)
        self.assertIn("<th scope=\"col\">Measure</th><th scope=\"col\">Spec</th><th scope=\"col\">Context</th>", rendered_specs)
        self.assertNotIn('data-label="Baseline"', rendered_specs)

        inferred = deepcopy(mcp)
        inferred.pop("metrics_mode")
        inferred["metrics"] = [{"label": "Rows", "spec": "maximum 30", "context": ""}]
        rendered_inferred = portfolio_build.render_flagship(inferred)
        self.assertIn('data-label="Spec">maximum 30</td>', rendered_inferred)
        self.assertIn('<td data-label="Context"></td>', rendered_inferred)
        self.assertIn(".flagship-metrics tbody td:empty { display: none; }", self.html)
        self.assertIn('<th scope="col">Baseline</th><th scope="col">Result</th>', self.html)

    def test_banner_omits_empty_account_fields_and_section_comments_escape_after_uppercase(self):
        self.assertNotIn("Account :", self.html)
        self.assertNotIn("Email :", self.html)
        self.assertIn("<!-- SECTION: RESEARCH &amp; CREDENTIALS -->", self.html)
        self.assertNotRegex(self.html, r"<!-- SECTION:[^>]*&AMP;")
        self.assertNotIn("&AMP;", self.html)

    def test_content_deduplication_copy_and_resume_metadata(self):
        self.assertEqual(self.config["site"]["og_title"], "Suriyadeepan Ramamoorthy — Senior AI & ML Engineer")
        self.assertEqual(self.config["hero"]["notice"], "**Open to Senior AI Engineer, Senior MLE, and Senior Data Scientist roles** (India, UAE/Gulf, remote). Connect on [LinkedIn](https://www.linkedin.com/in/suriyadeepanr/).")
        self.assertNotIn("actions", self.config["footer"])
        self.assertEqual(self.config["nav"]["links"][0], {"label": "Flagships", "href": "#flagships"})
        self.assertEqual(self.config["footer"]["columns"][0]["items"][0], {"label": "Flagships", "url": "#flagships"})
        self.assertEqual(self.config["hero"]["resume"]["view"]["href"], "https://docs.google.com/document/d/1EiOhIv953u_bVRiAPDSXAtXX4xRbG2alj6A1emlqNAs/preview")
        self.assertEqual(self.config["hero"]["resume"]["download"]["href"], "https://github.com/suriyadeepan/portfolio/raw/refs/heads/main/resume/SuriyadeepanRamamoorthy-Resume.pdf")
        pdf_path = ROOT / "resume/SuriyadeepanRamamoorthy-Resume.pdf"
        expected_size = round(pdf_path.stat().st_size / 1024)
        self.assertEqual(self.config["hero"]["resume"]["file_size"], f"PDF · {expected_size} KB")
        self.assertEqual(self.html.count('class="action-bar '), 1)
        self.assertNotIn('class="action-bar footer-action-bar"', self.html)
        self.assertIn("Independent AI Engineer", self.content_text)
        self.assertIn("Open-Source & Applied AI Systems", self.content_text)
        self.assertIn("Banking Text-to-SQL analytics system", self.content_text)
        self.assertIn("agent orchestration, tool calling", self.content_text)
        self.assertIn("guardrails", self.content_text)
        self.assertIn("Apache Airflow", self.content_text)
        self.assertIn("Detecting Parking Spaces in a Parcel using Satellite Images", self.content_text)
        research = self.html[self.html.index('<section class="sec" id="research">'):]
        research = research[:research.index("</section>")]
        self.assertEqual(research.count("<em>"), 7)
        self.assertNotIn("PhD Fellowship", self.content_text)
        self.assertNotIn("PhD Fellowship", self.html)
        self.assertNotIn("8×A100", self.content_text)
        self.assertNotIn("PiXart", self.content_text + self.html)
        self.assertNotIn("pilot", (self.content_text + self.html).lower())
        self.assertIn("property=\"og:title\" content=\"Suriyadeepan Ramamoorthy — Senior AI &amp; ML Engineer\"", self.html)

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
        self.assertEqual(self.html.count('class="action-bar '), 1)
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
        self.assertEqual(self.config["theme"]["font_mono"], '"JetBrains Mono", ui-monospace, monospace')
        self.assertEqual(self.config["theme"]["font_display"], '"Courier New", Courier, monospace')
        self.assertEqual(self.config["site"]["fonts_stylesheet"], "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&display=swap")
        self.assertEqual(self.config["site"]["og_image"], "https://suriyadeepan.github.io/portfolio/images/social.png")
        font_family_rules = [line.strip() for line in css.splitlines() if "font-family:" in line]
        self.assertEqual(font_family_rules, [
            "font-family: var(--font-mono);",
            "font-family: var(--font-display);",
            "font-family: var(--font-display);",
            "font-family: var(--font-mono);",
            "font-family: var(--font-display);",
            "font-family: var(--font-display);",
            "font-family: var(--font-mono);",
            "font-family: var(--font-mono);",
        ])
        for selector in (".flagship-card", ".flow-step", ".profile-drawer", "#projectsTable tbody td::before"):
            self.assertIn(selector, css)
        self.assertIn("border-radius: 0", css)
        self.assertIn('@media (max-width: 768px)', css)


if __name__ == "__main__":
    unittest.main()

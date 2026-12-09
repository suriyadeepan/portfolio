# Proof-of-Work Hub — Implementation Journal

## Decisions and implementation

- `content.yaml` remains the single source of truth; `build.py` statically generates the self-contained `index.html`.
- Added structured rendering for professional action bars, flagship evidence cards, ordered architecture steps, responsive evaluation tables, writing notes, and a collapsed `profile.json` details drawer. Rich text and link attributes continue to use the existing escaping helpers.
- Kept existing color tokens, theme toggle, zero-radius reset, terminal prompt mark, and filter JS. Reused the current theme variables for cards and flow steps.
- Added mobile `data-label` table cells and stacked the archive below 768px. Browser inspection exposed nav overflow at 320px; the narrow navigation now uses a wrapping flex layout.
- `images/social.png` was added to the repository after initial completion; it is 2400 × 1260 and visually carries the 8+ years positioning. The generated page now references it through `site.og_image`.
- Per user direction, left `pyproject.toml` package author metadata unchanged and scoped the zero-contact-data check to portfolio source/output, social metadata, and profile JSON.
- The user later set 8+ years as the authoritative experience wording, replacing the earlier value. Updated the requirements, hero, SEO description, metric, profile JSON, regression checks, and social preview metadata together.
- Added the completion maintenance tutorial as required by the repository instructions.
- At the user's request, restored the original font system: JetBrains Mono is the only externally loaded font for body/UI text, while the existing Courier New display stack remains in use for headings and metric figures. Removed the Inter stylesheet import and prose/metric-label CSS overrides.
- The first link test compared a raw `&` against correctly escaped `&amp;` HTML; it now compares decoded HTML. `git diff --check` caught a blank repository-link slot that emitted trailing spaces; the renderer omits that slot. Chromium found a 320px navigation overflow; the narrow nav was changed to a wrapping flex layout and rechecked.

## Verification evidence

- `uv run python -c 'from pathlib import Path; import yaml; yaml.safe_load(Path("content.yaml").read_text(encoding="utf-8")); print("YAML parses")'` — passed.
- `uv run python -m py_compile build.py` — passed.
- `uv run python -m unittest discover -s tests -v` — 7 tests passed. Coverage includes rendered metrics, flagship evaluation/artifacts, writing and profile sections, filter behavior hooks, action/SEO links, facts and URLs, portfolio-output contact-data scans, responsive CSS hooks, and contrast ratios for text/link tokens in both palettes.
- `uv run python build.py` run twice — passed; generated output was identical.
- `git diff --check` — passed after removing an empty repository-link template line that emitted trailing spaces.
- Font restoration verification: `uv run python -m unittest discover -s tests -v` — 7 tests passed; YAML parsing passed; `uv run python build.py` run twice and generated output remained stable; `git diff --check` passed. `rg` confirmed no Inter references in `content.yaml`, `style.template.css`, or generated `index.html`; the generated stylesheet link loads JetBrains Mono only and retains the JetBrains Mono/Courier New theme variables.
- Chromium headless/CDP local-page inspection — light and dark screenshots checked. At emulated widths 320, 390, 768, and 1280 CSS px, document/body widths matched the content viewport; no page-level horizontal overflow remained. At mobile widths the project filter hid unmatched rows, the profile drawer stayed closed by default, and project rows were block cards with label pseudo-elements. At 320px the metric strip was 2×2. Dark mode showed readable token-based text in flagship cards, flow steps, metrics, and the profile drawer.
- Search of `content.yaml` and generated `index.html` found no phone number, personal email, legacy domain, or stale experience-duration claim. The experience count is 8+ years; Falcon-40B is dated Feb – Sep 2023; all three named repository URLs use their exact paths.

## Remaining manual work

- The public `og:image` URL returned HTTP 404 during this check because the asset is on the feature branch, not the deployed GitHub Pages branch. Merge/deploy the feature branch before expecting the hosted preview to load; no deployment was performed here.
- No hosted deployment was performed as part of this local content/rendering task.

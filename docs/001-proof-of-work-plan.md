# Proof-of-Work Hub — Plan

## P001. Scope and approach

- **P001.1** Extend `content.yaml` with the revised facts, action links, metrics, active work, three flagship systems, neutral tags, writing index, and JSON profile data in its lower-page location. Requirements: R001–R005.
- **P001.2** Extend `build.py` with structured renderers for action links, flagship architecture/evaluation/artifact blocks, writing notes, and the collapsed profile drawer. Preserve safe escaping, accessible labels, and external-link behavior. Requirements: R001.1–R001.2, R002–R004.
- **P001.3** Extend `style.template.css` with zero-radius responsive styles for cards, flows, tables, details, and writing strip while retaining the original JetBrains Mono body/UI and Courier New display typography. Requirements: R001.2, R004.5–R004.9.
- **P001.4** Regenerate `index.html` using `build.py`; treat generated HTML as output, not an independent source. Requirements: R001.1, R005.1.
- **P001.5** No new runtime or deployment dependency is planned. Keep project status in the canonical TODO; record implementation history/evidence in the journal once execution begins.

## P002. Files and dependencies

- **P002.1** Inputs/source: `content.yaml`, `build.py`, `style.template.css`.
- **P002.2** Generated output: `index.html`.
- **P002.3** Feature records: `docs/001-proof-of-work-requirements.md`, this plan, `docs/001-proof-of-work-todo.md`, `docs/001-proof-of-work.md`; `.current` remains local. Create TODO and journal with execution kickoff, not during planning.
- **P002.4** Build dependencies remain Python and PyYAML as declared in `pyproject.toml`/`uv.lock`.
- **P002.5** Add durable renderer and output regression checks in `tests/test_build.py` using stdlib `unittest` and the existing PyYAML dependency, as permitted by P004.5.
- **P002.6** At completion, add the concise user-facing maintenance guide `docs/tutorial-001-proof-of-work.md` as required by `AGENTS.md`.
- **P002.7** Use the supplied `images/social.png` as the social preview asset.

## P003. Compatibility matrix

| Area | Status | Evidence / check |
| --- | --- | --- |
| Build runtime | VERIFIED | `pyproject.toml` requires Python `>=3.14`; `.python-version` is `3.14`; `uv` reports Python 3.14.10 in the build environment. |
| CPU architecture | VERIFIED | Current build host is Darwin `arm64`; the generator uses Python and PyYAML with no architecture-specific code. |
| Native dependencies | VERIFIED | Declared dependency is PyYAML; no native extension or container dependency is evident in the generator. Parse YAML and run build. |
| Container format | VERIFIED N/A | No container build or container deployment is configured; output is static HTML. |
| Deployment output | VERIFIED | `build.py` emits a self-contained HTML page with inline CSS/JS and SVG favicon; no client-side YAML loading. Static host output remains `index.html`. |
| Deployment target | ASSUMED | The portfolio URL implies static GitHub Pages hosting; the social-image URL currently returns 404 because the feature branch is not deployed. No deploy was performed. |
| Browser target | VERIFIED | Chromium headless inspection confirmed light/dark rendering, filters, `<details>`, and responsive layout at 320, 390, 768, and 1280 CSS px. |
| Preview image | VERIFIED | `images/social.png` is a 2400 × 1260 PNG and its “8+ YEARS” text matches the updated fact; `site.og_image` uses the absolute portfolio URL. |

## P004. Risks and mitigations

- **P004.1** Generator expansion may disrupt existing editorial layout or filter behavior. Add focused renderer branches, preserve current filter IDs/ARIA, regenerate, and inspect output.
- **P004.2** Dense evidence may overflow on mobile or reduce readability. Use wrapping flow nodes, `data-label` table cells, and responsive checks below 768px.
- **P004.3** Requirements contain both dense and reranked latency values and a generation-cost value. Preserve their stated labels exactly; do not infer missing benchmark context.
- **P004.4** Zero-contact-data checks must cover HTML social metadata and profile JSON as well as YAML. Search portfolio outputs before completion; leave package author metadata unchanged per user direction.
- **P004.5** Use durable stdlib `unittest` regression coverage for generator output and accessibility/responsive hooks; this adds no runtime dependency.

## P005. Acceptance and validation

- **P005.1** Requirements R001–R004 render through the static generator, retain the established tokens, toggle, terminal mark, and accessible filters.
- **P005.2** YAML parses and `python build.py` (through `uv`) completes; a repeated build produces no uncommitted output diff.
- **P005.3** Search `content.yaml`, generated `index.html`, its social metadata, and profile JSON for prohibited contact data/domain and stale facts; confirm exact links and Falcon dates. Package author metadata remains unchanged per user direction.
- **P005.4** Inspect light and dark states and widths around 768px and narrower for contrast, wrapping, table cards, and horizontal overflow.
- **P005.5** Record commands, results, and any hosted deployment follow-up in the journal; distinguish automated checks from browser/manual verification.

## P006. Requirement traceability

- **P006.1** Content and data: R001–R003, R004.2–R004.4.
- **P006.2** Rendering, styling, layout, and metadata: R001.1–R001.2, R004.5–R004.9.
- **P006.3** Build and quality evidence: R001.3–R001.5, R005.
- **P006.4** Completion tutorial and final manual-step note: R005.4, P002.6.

## P007. Approved fact and preview update

- **P007.1** Apply the latest user direction that 8+ years is the authoritative experience wording across content, SEO description, profile JSON, and metrics. Requirements: R002.1, R002.2, R002.5.
- **P007.2** Set `site.og_image` to the hosted URL for the supplied social preview and regenerate `index.html`. Requirements: R004.8, R005.1–R005.2.
- **P007.3** Update regression checks and record the changed source-of-truth decision. Requirements: R005.2, R005.4.

## P008. Restore original typography

- **P008.1** Remove Inter from the Google Fonts stylesheet and CSS overrides; retain JetBrains Mono for body/UI and Courier New for display. Regenerate the static page and verify typography references. Requirement: R004.6.

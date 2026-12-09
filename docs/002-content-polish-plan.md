# Portfolio Content and Generator Polish — Plan

## P001. Scope and approach

- **P001.1** Update metadata, navigation, hero notice/resume links, copy, project evidence, metrics, and research content in `content.yaml`. Requirements: R001–R004.
- **P001.2** Make the banner comment omit empty account fields, escape section headings in the correct order, and render baseline/result/context or spec/context flagship tables based on project mode/data. Requirements: R005.1–R005.3.
- **P001.3** Within `@media (max-width: 768px)`, hide `.flagship-metrics tbody td:empty`. Do not modify font declarations, palette tokens, geometry, or the social image setting. Requirements: R001.2, R003.6, R005.4.
- **P001.4** Retain both public resume links, change the Google Docs path to `/preview`, and set the size label from the checked-in PDF's filesystem size. Requirements: R001.3, R002.5.
- **P001.5** Obtain claim-verification and bounded typed-response examples and the MCP specification values from the exact `nse-rag` and `nse-mcp` repositories/configuration/tests. Do not fabricate fields, measurements, or examples. Clearly identify the banking trace as synthetic. Requirements: R001.5, R003.1–R003.5.
- **P001.6** Regenerate `index.html`; add regression coverage for output invariants and spec-table rendering, run existing and updated checks, and inspect light/dark/mobile output. Requirements: R005.

## P002. Files and dependencies

- **P002.1** Source and renderer: `content.yaml`, `build.py`, `style.template.css`.
- **P002.2** Generated output: `index.html`.
- **P002.3** Resume metadata source: `resume/SuriyadeepanRamamoorthy-Resume.pdf` (filesystem size only).
- **P002.4** Regression coverage: `tests/test_build.py`.
- **P002.5** Feature records: `docs/002-content-polish-requirements.md`, this plan, `docs/002-content-polish-todo.md`, and `docs/002-content-polish.md`; `.current` remains local.
- **P002.6** Existing build dependencies remain Python and PyYAML; no new runtime dependency is planned.

## P003. Compatibility matrix

| Area | Status | Evidence |
| --- | --- | --- |
| Runtime | VERIFIED | `pyproject.toml` requires Python `>=3.14`; `.python-version` is `3.14`; prior feature records document `uv` using Python 3.14.10. |
| CPU architecture | VERIFIED | Prior feature record documents the build host as Darwin `arm64`; the generator uses portable Python/PyYAML. |
| Native dependencies | VERIFIED | PyYAML is the only declared runtime dependency; no native extension is used by the static generator. |
| Container format | VERIFIED N/A | The output is self-contained static HTML; no container build is configured. |
| Deployment target | ASSUMED | The public portfolio URL indicates static GitHub Pages hosting. This task does not deploy. |
| Browser target | VERIFIED | Prior feature verification recorded Chromium checks at 320, 390, 768, and 1280 CSS px, including light/dark mode and responsive behavior. |

## P004. Risks and mitigations

- **P004.1** The displayed resume size may be stale. Calculate it from filesystem metadata and keep the public links intact.
- **P004.2** External repository fixtures may differ from the requested examples. Select only existing, checked-in examples and cite their relevant source paths in the implementation journal.
- **P004.3** Switching flagship table schemas may affect mobile labels. Render columns from the selected schema and omit empty cells; assert both table modes.
- **P004.4** CSS output can drift unintentionally. Compare font declarations and theme tokens before/after and confirm only the requested mobile empty-cell rule is added.
- **P004.5** Keep the existing `.gitignore` working-tree edit untouched while planning and implementation; it predates this feature and was explicitly retained by the user.

## P005. Acceptance and validation

- **P005.1** `content.yaml` parses, `python build.py` regenerates `index.html`, and a repeated build is deterministic.
- **P005.2** Generated output has the requested metadata, hero notice, navigation/footer links, factual copy, seven papers, retained resume links, genuine repository snippets, and correct flagship table schemas; no duplicate footer action block remains.
- **P005.3** Assert `content.yaml` and generated HTML have no phone/email, prohibited domain, stale `PiXart`/`pilot`, `&AMP;`, blank account/email labels, or placeholder artifact tokens.
- **P005.4** Confirm `site.og_image`, 8+ years, `font_mono`, `font_display`, `fonts_stylesheet`, and every CSS `font-family` rule remain unchanged. Confirm zero horizontal overflow and readable tables in both themes below 768px.
- **P005.5** Record automated results separately from browser/manual and hosted verification. No deployment is part of this plan.

## P006. Traceability

- **P006.1** Content and contact-data constraints: R001, R002, R003.1–R003.4, R004.
- **P006.2** Renderer and CSS behavior: R005.1–R005.4.
- **P006.3** Build, regression, browser, and content-data scan evidence: R001.3, R005.5.

## P007. Copy-only follow-up

- **P007.1** Update only the `hero.currently_building` vram8_bench label and the four `nse-mcp` flagship metric values/contexts in `content.yaml`, preserving the existing `spec` schema and `metrics_mode`. Requirements: R006.1–R006.2.
- **P007.2** Run `python build.py` to regenerate `index.html`, then inspect the diff to confirm it changes only those content blocks. Do not edit CSS, font declarations, or layout. Requirements: R006.3.
- **P007.3** Record the exact build and diff verification evidence in the implementation journal. Files: `docs/002-content-polish.md`.

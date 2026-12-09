# Proof-of-Work Hub — TODO

Status is canonical here. Automated checks and browser/live verification are tracked separately.

| ID | Task | Implementation | Automated | Browser | Hosted/live |
| --- | --- | --- | --- | --- | --- |
| T001 | Extend renderer and CSS for actions, flagship cards, writing strip, collapsed profile drawer, typography, metadata, and mobile layouts. Files: `build.py`, `style.template.css`. Refs: R001.1–R001.2, R004.5–R004.9; P001.2–P001.3. Accept: structures render accessibly, escape content, use current tokens, retain filters, and stack below 768px. | [x] | [x] | [x] | N/A |
| T002 | Update source content and facts, tags, actions, metrics, current work, flagships, writing, and profile data. File: `content.yaml`. Refs: R001.3–R001.5, R002–R004.4; P001.1. Depends: T001. Accept: all specified facts and exact links are present, with no prohibited contact data/domain or invented claims. | [x] | [x] | [x] | N/A |
| T003 | Add durable regression tests for YAML/build rendering and key output constraints. Files: `tests/test_build.py`. Refs: R001, R004, R005.1–R005.2; P002.5, P005.1–P005.3. Depends: T001–T002. Accept: tests verify required sections, accessible filter hooks, metadata, no stale facts/forbidden domain/PII, and valid generated HTML markers. | [x] | [x] | N/A | N/A |
| T004 | Regenerate `index.html` from YAML and verify deterministic output. File: `index.html`. Refs: R001.1, R005.1–R005.2; P001.4, P005.2–P005.3. Depends: T001–T003. Accept: YAML parses, build succeeds, rebuild yields no diff, and exact URLs/Falcon dates are present. | [x] | [x] | [x] | N/A |
| T005 | Inspect light/dark theme and narrow-screen layout; record any remaining manual preview-image work. Files: rendered page and `docs/001-proof-of-work.md`. Refs: R004.6–R004.8, R005.3–R005.4; P003–P005. Depends: T004. Accept: no horizontal overflow at mobile widths; contrast, details, filters, and stacked cards remain usable; report verification evidence and any OG image TODO. | [x] | [x] | [x] | N/A |
| T006 | Add the completion tutorial for maintaining source content, rebuilding the static page, and adding the remaining preview asset. File: `docs/tutorial-001-proof-of-work.md`. Refs: R005.4; P002.6, P006.4. Depends: T001–T005. Accept: concise steps match the implemented YAML/build workflow and clearly identify the preview-image TODO. | [x] | N/A | N/A | N/A |

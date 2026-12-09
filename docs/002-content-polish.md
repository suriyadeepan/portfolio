# Portfolio Content and Generator Polish — Implementation Journal

## Decisions

- Preserve the original JetBrains Mono/Courier New typography, `site.og_image`, editorial palette, zero-radius geometry, and 8+ years wording.
- Keep both public resume links, change the Google Docs route to `/preview`, and calculate the displayed PDF size from filesystem metadata.
- Remove the PhD/fellowship item from portfolio source content; the current Saama date range remains unchanged.
- Use checked repository examples/specifications for `nse-rag` and `nse-mcp`; label the banking example as synthetic.

## Implementation history

The plan was approved by the user after removing the resume privacy check. T001 source review found:

- `nse-rag` main at `ea1f23d92142dca767d51b6e8113f2dfcc27bccb`: `eval/claim-validation.md` records the November 21, 2026 SLBM claim as **Needs review** because cited circular `cbe480f0ca976c14`, PDF p. 3, is titled for a June 6, 2026 session. The source notes that the page supports the general fund-obligation statement but not the November date.
- `nse-mcp` at `830d91b7ca8848391aae1fbb43955b4153dcceb4`: `tests/test_mcp_server.py` contains structured empty-result responses including `compute_indicators` with `values: []`, `indicator_status: {"SMA": "no_data"}`, and `returned_count: 0`; `test_mcp_tool_results_are_capped_at_thirty_rows` verifies a 45-row handler result is capped at 30. `src/server/tools.py` defines `MAX_MCP_RESULT_ROWS = 30`. `src/server/validation.py` defines stable `invalid_input` and `data_unavailable` analytics codes with a code/message schema; `tests/test_analytics_queries.py` asserts the exact mapping.
- MCP specifications: `pyproject.toml` requires Python `>=3.15`, while `Dockerfile.lambda` uses the Python 3.14 Lambda base image; server code uses DuckDB with partitioned Parquet and `Asia/Kolkata`; Terraform provisions Lambda/Function URL/IAM/CloudWatch; tests and `scripts/verify_remote_analytics.py` cover tests and local/remote parity.
- The checked-in resume PDF is 97,047 bytes (95 KB rounded as currently displayed).

Record implementation changes and verification evidence here as tasks are completed; keep task status only in `docs/002-content-polish-todo.md`.

- Updated `content.yaml` with the revised metadata, Flagships links, concise availability notice, retained resume actions and `/preview` URL, source-backed project snippets/specs, corrected role/stack copy, and seventh research paper. Removed the PhD fellowship bullet and the duplicate `footer.actions` data.
- Added the verified nse-rag date-mismatch claim review and nse-mcp structured no-data test response. The banking SQL trace is explicitly labeled synthetic.
- Updated `build.py` to omit empty banner fields, escape section comments after uppercasing, and support baseline/result/context and spec/context flagship tables. Added the empty mobile context-cell rule without changing typography declarations.
- The resume PDF contents were not read or scanned, per the user's direction. Its filesystem size is 97,047 bytes; the displayed size remains 95 KB.

## Verification evidence

Automated verification: YAML parsing succeeded; `uv run python -m unittest discover -s tests -v` passed all 10 tests. Two consecutive `uv run python build.py` runs produced the same `index.html` SHA-256 (`b51a430401cb1f81f2b66c0893b858b2d1a1325f8322af784dfa5184027e11c5`). Regression tests cover the requested markers, seven papers, contact-data scan of YAML/HTML, both flagship metric schemas, file-size metadata, and fonts. A baseline comparison confirmed `font_mono`, `font_display`, `fonts_stylesheet`, `site.og_image`, and all CSS `font-family` declarations are unchanged. Generated HTML searches found no stale markers, blank account/email labels, or template placeholders.

Browser verification: Chrome device-metrics emulation at 320, 390, 768, and 1280 CSS px reported document/body widths equal to viewport width at each size. At widths through 768px the project table rows display as stacked blocks, its header is hidden, metrics remain in responsive columns, and empty flagship context cells are hidden. At 1280px the archive retains table rows and empty contexts are regular table cells. Light and dark theme screenshots at 390px were visually reviewed; computed body backgrounds were `rgb(242, 240, 233)` and `rgb(14, 14, 12)` respectively. No hosted deployment was performed or needed for this change.

## Copy-only follow-up

- Added requirement R006, plan P007, and task T009 for the exact vram8_bench and nse-mcp metrics wording; no layout or typography work was included.
- Updated `content.yaml` with the parenthesized vram8_bench label and the four requested `spec`/`context` pairs. `metrics_mode: "specs"` remains unchanged.
- `python build.py` could not run because `python` is unavailable in the shell (`zsh: command not found: python`). The repository-prescribed fallback `uv run python build.py` succeeded and wrote `index.html`.
- Inspected `git diff -- content.yaml index.html`: the generated HTML changed only the currently-building line and the nse-mcp metrics table. No CSS, font, or layout files changed. `git diff --check` passed.

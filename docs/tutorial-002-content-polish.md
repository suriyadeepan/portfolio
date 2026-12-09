# Maintaining the Portfolio Content

Edit `content.yaml`; `build.py` generates the self-contained `index.html`.

## Update content

- Keep project details, links, metrics, and artifact snippets tied to verified source material. Label synthetic examples clearly.
- Standard flagship metrics use `label`, `baseline`, `result`, and `context`. A specification table sets `metrics_mode: "specs"` and uses `label`, `spec`, and `context`.
- The `nse-rag` claim review is documented in its repository at `eval/claim-validation.md`; the `nse-mcp` structured responses and output cap are covered in `tests/test_mcp_server.py`.
- Keep both public resume links in `hero.resume`. Use the Google Docs `/preview` URL and update `file_size` from the checked-in PDF's filesystem size when that file changes.
- Preserve the original JetBrains Mono body/UI and Courier New display font settings, theme tokens, zero-radius geometry, and `site.og_image`.

## Build and verify

From the repository root, run:

```bash
uv run python build.py
uv run python -m unittest discover -s tests -v
```

Review `index.html` after the build. Check that the flagship section, mobile metric tables, footer sections, and seven research papers render correctly. The build remains static and does not require a separate client-side content loader.

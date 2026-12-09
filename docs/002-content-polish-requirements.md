# Portfolio Content and Generator Polish — Requirements

## R001. Scope and preserved design

- **R001.1** Keep `content.yaml` as the source of truth and regenerate `index.html` with `build.py`.
- **R001.2** Preserve `site.og_image`, the 8+ years wording, editorial palette, zero-radius geometry, and current font system. Do not change `font_mono`, `font_display`, `fonts_stylesheet`, or any CSS `font-family` rule.
- **R001.3** Keep the existing public resume links, change the Google Docs URL to `/preview`, and keep the PDF file-size label synchronized using the checked-in file's filesystem metadata.
- **R001.4** Remove the PhD/fellowship entry from `content.yaml` and generated output. No change to Saama dates is requested; the current range remains unless later evidence requires correction.
- **R001.5** Use verified facts for real project snippets and specifications. Clearly label synthetic banking examples.

## R002. Metadata, navigation, hero, and footer

- **R002.1** Set `site.og_title` to `Suriyadeepan Ramamoorthy — Senior AI & ML Engineer` without changing `site.og_image`.
- **R002.2** Add a `Flagships` navigation link targeting `#flagships` before `Projects`, and the equivalent item to the footer Sections column before Projects.
- **R002.3** Remove `footer.actions`; retain the equivalent links in `footer.columns[Links]` without duplicate footer link blocks.
- **R002.4** Set `hero.notice` to: `**Open to Senior AI Engineer, Senior MLE, and Senior Data Scientist roles** (India, UAE/Gulf, remote). Connect on [LinkedIn](https://www.linkedin.com/in/suriyadeepanr/).`
- **R002.5** Preserve both resume actions, change the Google Docs URL from `/edit?usp=sharing` to `/preview`, and keep `file_size` accurate for the linked PDF.

## R003. Flagship evidence and responsive metrics

- **R003.1** Replace the banking artifact placeholders with a clearly synthetic banking query, SQL, validation, and auto-correction trace. Set its caption to `Synthetic banking schema · validation & auto-correction trace`.
- **R003.2** Replace the `nse-rag` illustrative placeholder with a real claim-verification output from the `nse-rag` repository, including an actual date-mismatch catch and source citation.
- **R003.3** Replace the `nse-mcp` illustrative response with a real bounded typed JSON tool-call response from the `nse-mcp` repository.
- **R003.4** Set the `nse-rag` Average latency context to `24 labeled queries` and Generation cost context to `Excl. rerank & hosting`.
- **R003.5** Render `nse-mcp` metrics as `Measure | Spec | Context` when `metrics_mode: specs` is set or no rows provide a baseline. Use concrete, repository-verified Runtime, Query engine, Provisioning, and Verification specifications; do not show em-dash baselines.
- **R003.6** On mobile, hide empty flagship metric cells so no dangling `Context:` label appears.

## R004. Project, experience, stack, and research content

- **R004.1** Change `PiXart` to `PixArt` and normalize `8×A100` to `8x A100` in project and experience copy.
- **R004.2** Set the current independent role to `Independent AI Engineer` with sublabel `Open-Source & Applied AI Systems`.
- **R004.3** Replace `Banking Text-to-SQL pilot` with `Banking Text-to-SQL analytics system`.
- **R004.4** In the stack list, use lowercase `guardrails`, add `agent orchestration` and `tool calling`, and spell `Apache Airflow` in full.
- **R004.5** Add the paper *Detecting Parking Spaces in a Parcel using Satellite Images* (arXiv:1909.05624) to the 2019 research row so it contains the seventh paper represented by the existing metric.

## R005. Generator and verification

- **R005.1** Omit blank `Account :` and `Email :` lines from the generated HTML comment when their configured values are empty.
- **R005.2** Escape section titles before uppercasing them in generated HTML comments, preventing `&AMP;` output.
- **R005.3** Extend flagship rendering to support both four-column baseline/result/context tables and three-column spec/context tables; omit empty context cells cleanly.
- **R005.4** Preserve the typography declarations exactly while making only the requested empty-cell mobile CSS change.
- **R005.5** Verify YAML parsing and generated output; scan `content.yaml` and `index.html` for phone numbers, personal email addresses, `suriya.app`, `PiXart`, `pilot`, `&AMP;`, blank account/email labels, and artifact placeholders. Verify seven papers, no duplicate footer actions, unchanged fonts and `site.og_image`, plus light/dark and narrow-screen rendering.

## R006. Copy-only follow-up

- **R006.1** In `hero.currently_building`, change the `vram8_bench` label to `vram8_bench (local-LLM benchmarking for 8 GB VRAM)`.
- **R006.2** In the `nse-mcp` flagship metrics, preserve the `spec` value key and set Runtime to `Python 3.14 AWS Lambda container` / `Containerized runtime`; Query engine to `DuckDB over S3-partitioned Parquet` / `IST trading sessions`; Provisioning to `Terraform-managed AWS Lambda & Function URL` / `IAM · CloudWatch`; and Verification to `pytest suite & local/remote parity checks` / `stdio · Streamable HTTP`, where each pair is value / context.
- **R006.3** Regenerate `index.html` with `python build.py`. The generated diff must be limited to the currently-building label and the four `nse-mcp` metric rows. No CSS, font, or layout changes are in scope.

# Proof-of-Work Hub — Requirements

## R001. Source and design constraints

- **R001.1** Treat `content.yaml` as the source of truth and inspect how it renders into `index.html`; regenerate the HTML through the existing build when complete.
- **R001.2** Preserve the editorial design system: zero-radius geometry, existing light/dark theme toggle and color tokens, accessible project filters, and minimalist terminal prompt mark.
- **R001.3** Do not include personal phone numbers or email addresses in `content.yaml`, `index.html`, HTML social metadata, or the profile JSON block.
- **R001.4** Do not use the legacy personal domain identified in the approved task.
- **R001.5** Use only verified facts and specified details; do not invent claims, blog post URLs, or benchmark numbers.

## R002. Hero, actions, and profile facts

- **R002.1** State 8+ years of experience consistently, matching the latest user direction and supplied social image.
- **R002.2** Add a crisp two-sentence summary covering 8+ years building end-to-end ML, NLP, and LLM systems across finance, healthcare, and generative media, focused on hybrid RAG, agentic Text-to-SQL, evaluation harnesses, and cloud/MLOps.
- **R002.3** Add `currently_building` with `speckit-lite` linked to `https://github.com/suriyadeepan/speckit-lite` and `vram8_bench` as active local-LLM 8 GB VRAM benchmarking work (no link required).
- **R002.4** Add zero-PII Hero and Footer actions for LinkedIn (`https://www.linkedin.com/in/suriyadeepanr/`), GitHub (`https://github.com/suriyadeepan`), Google Scholar (`https://scholar.google.com/citations?user=oKeMQ2UAAAAJ&hl=en`), and Blog (`https://suriyadeepan.github.io`).
- **R002.5** Rebalance the four metrics to: `8+ Years · Teams of 4–7` (end-to-end systems across finance, healthcare, generative media); `43.7% → 85.0% Recall@5` (hybrid retrieval and eval harnesses, Mashreq Text-to-SQL and `nse-rag`); `8x A100 · Self-Hosted 40B` (distributed diffusion training and private Falcon-40B serving on Azure); `7 Papers · 100+ Citations` (*Nature Scientific Reports*, BioNLP, SciPy and PyCon India talks).
- **R002.6** Date Falcon-40B Feb – Sep 2023.

## R003. Flagship system deep dives

- **R003.1** Add three `flagship_projects` above the filterable Projects Table, each with a zero-radius editorial card, architecture steps, compact evaluation/metrics table, and monospace artifact snippet; use no decorative icons.
- **R003.2** Banking Text-to-SQL / Agentic Analytics (Synechron · Mashreq): show Business Query → Hybrid Schema Retrieval (Dense + BM25 + Cohere Rerank) → Disambiguation & Grounded SQL Gen → Syntax / Schema / Execution Validation + Auto-Correction → Multi-Model Fallback Routing + Langfuse. Include Sample schema Recall@5 43.7% → 85.0% and MRR 49.5% → 90.0%, plus a compact disambiguation/validated SQL and automated error-localization example.
- **R003.3** `nse-rag` linked to `https://github.com/suriyadeepan/nse-rag`: show 7,591 Regulatory PDFs (36,853 chunks) → OpenAI Embeddings + ChromaDB and BM25 → Reciprocal Rank Fusion → Cohere Rerank → Claim-Level Citation Validator. For 24 labeled queries, include Dense vs Hybrid + Rerank Recall@5 43.75% → 72.92%, MRR 0.41 → 0.72, average latency 0.70 s hybrid / 1.46 s with rerank, and generation cost ~ $0.0007/answer. Show Supported / Unsupported / Needs review with PDF page citation and flagged date mismatch.
- **R003.4** `nse-mcp` linked to `https://github.com/suriyadeepan/nse-mcp`: show S3 Partitioned Parquet → DuckDB Analytics Layer (IST sessions) → AWS Lambda Container (Auth Function URL) → Typed MCP Tools (stdio / Streamable HTTP) → Terraform + IAM + CloudWatch + pytest. State bounded outputs, stable error codes, explicit missing-value handling, and remote/local parity checks; show compact typed JSON tool response with bounded output and explicit error/missing-value schema.

## R004. Archive, writing, and presentation

- **R004.1** Keep the accessible filterable Projects Table directly below the flagships as the searchable full archive.
- **R004.2** Replace defensive `prototype` / `pilot` project badges with neutral engineering tags: `Enterprise System`, `AWS Serverless`, `Open Source`, `Published Research`.
- **R004.3** Ensure repository links use exact paths for `nse-rag`, `nse-mcp`, and `speckit-lite`, never the GitHub profile as a repo link.
- **R004.4** Add compact writing content linked to `https://suriyadeepan.github.io`; retain existing verified post links if present, otherwise use the blog index with 2–3 topic tags and no invented slugs.
- **R004.5** Render the JSON profile spec lower on the page in an accessible, collapsed-by-default `<details>` drawer labeled `profile.json`.
- **R004.6** Use monospace for UI chrome, tags, metrics, timestamps, table headers, architecture nodes, and code/JSON; use a legible sans-serif stack for prose and project descriptions.
- **R004.7** At widths below 768px, stack filterable table rows as zero-radius cards with `data-label` or equivalent and no horizontal overflow; stack metrics 2×2 or one column and flagship cards cleanly.
- **R004.8** Add description, OpenGraph title/description/type `website`/URL `https://suriyadeepan.github.io/portfolio/`/image, and Twitter `summary_large_image` metadata. Use an existing suitable preview asset, or leave a clear TODO comment for one.
- **R004.9** Render the positioning summary, Currently Building line, and four actions in Hero and Footer; render metrics directly below Hero, flagships before Projects, and a compact Writing & Technical Notes strip.

## R005. Verification

- **R005.1** Validate YAML parsing and run the content-to-HTML build; confirm generated `index.html` is current and `og:image` references the supplied social preview.
- **R005.2** Search `content.yaml`, generated `index.html`, its social metadata, and the `profile.json` data for phone numbers, personal email addresses, the prohibited legacy domain, stale experience-duration claims, Falcon dates, and exact repository URLs. Package author metadata is outside this portfolio-output scan and remains unchanged per user direction.
- **R005.3** Verify light/dark legibility for flagships, flow blocks, details drawer, and mobile stacked table; verify responsive behavior without horizontal overflow.
- **R005.4** Report exact changed files and any remaining manual step, including an OpenGraph preview asset if needed.

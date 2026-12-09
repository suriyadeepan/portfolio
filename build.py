#!/usr/bin/env python3
# =============================================================================
# build.py — regenerates index.html from content.yaml
# Account : <fill in account name in content.yaml -> account.name>
# Email   : <fill in email in content.yaml -> account.email>
#
# Usage:
#   pip install pyyaml
#   python build.py                       # content.yaml -> index.html
#   python build.py -c my.yaml -o out.html
#
# Files expected next to this script:
#   content.yaml          all text, links, colours and settings
#   style.template.css    CSS with {{TOKENS}} / {{COLUMN_RULES}} / {{COLUMN_RESET}}
# =============================================================================
import argparse
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required:  pip install pyyaml")

HERE = Path(__file__).resolve().parent


# --------------------------------------------------------------------------
# Inline rich-text: **bold**, *italic*, `code`, [label](url)
# --------------------------------------------------------------------------
_TOKEN = re.compile(
    r"`(?P<code>[^`]+)`"
    r"|\*\*(?P<bold>.+?)\*\*"
    r"|\*(?P<em>[^*]+?)\*"
    r"|\[(?P<label>[^\]]+)\]\((?P<url>[^)\s]+)\)"
)


def esc(text):
    """HTML-escape plain text (quotes are left alone, only used in text nodes)."""
    return html.escape(str(text), quote=False)


def attr(text):
    """HTML-escape for attribute values."""
    return html.escape(str(text), quote=True)


def is_external(url):
    return re.match(r"^https?://", str(url)) is not None


def link(url, inner_html, extra_class=""):
    """Build an <a>; external links open in a new tab."""
    cls = f' class="{extra_class}"' if extra_class else ""
    ext = ' target="_blank" rel="noopener"' if is_external(url) else ""
    return f'<a{cls} href="{attr(url)}"{ext}>{inner_html}</a>'


def rich(text):
    """Convert the mini-markup to safe HTML."""
    text = "" if text is None else str(text)
    out, pos = [], 0
    for m in _TOKEN.finditer(text):
        out.append(esc(text[pos:m.start()]))
        if m.group("code") is not None:
            out.append(f"<code>{esc(m.group('code'))}</code>")
        elif m.group("bold") is not None:
            out.append(f"<strong>{rich(m.group('bold'))}</strong>")
        elif m.group("em") is not None:
            out.append(f"<em>{rich(m.group('em'))}</em>")
        else:
            out.append(link(m.group("url"), rich(m.group("label"))))
        pos = m.end()
    out.append(esc(text[pos:]))
    return "".join(out)


# --------------------------------------------------------------------------
# Small renderers
# --------------------------------------------------------------------------
def logo_svg(polygons, indent):
    pad = " " * indent
    polys = "\n".join(
        f'{pad}    <polygon points="{attr(p)}" />' for p in polygons
    )
    return (
        f'{pad}<svg viewBox="0 0 100 100" aria-hidden="true">\n'
        f'{pad}  <g fill="var(--accent)">\n{polys}\n{pad}  </g>\n'
        f"{pad}</svg>"
    )


def favicon_href(cfg):
    """Inline SVG favicon that follows the light/dark palettes."""
    light, dark = cfg["theme"]["light"], cfg["theme"]["dark"]
    polys = "".join(f"<polygon points='{p}'/>" for p in cfg["brand"]["favicon_polygons"])
    svg = (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>"
        f"<style>.g{{fill:{light['bg']}}}.m{{fill:{light['accent']}}}"
        f"@media(prefers-color-scheme:dark){{.g{{fill:{dark['bg']}}}.m{{fill:{dark['accent']}}}}}</style>"
        f"<rect class='g' width='100' height='100'/><g class='m'>{polys}</g></svg>"
    )
    return "data:image/svg+xml," + quote(svg, safe="/:=.,'() ")


def css_tokens(theme):
    def block(selector, values, scheme, extra=""):
        decls = "\n".join(f"      --{k}: {v};" for k, v in values.items())
        return f"    {selector} {{\n{extra}{decls}\n      color-scheme: {scheme};\n    }}"

    root_extra = (
        f"      --font-mono: {theme['font_mono']};\n"
        f"      --font-display: {theme['font_display']};\n\n"
    )
    root = block(":root", theme["light"], "light", root_extra)
    root = root.replace(
        "      color-scheme: light;\n    }",
        "      color-scheme: light;\n\n"
        f"      --col: {theme['column_width']};\n"
        f"      --label: {theme['label_width']};\n"
        "      --gutter: max(16px, calc((100% - var(--col)) / 2));\n    }",
    )
    dark = block('html[data-theme="dark"]', theme["dark"], "dark")
    return root + "\n\n" + dark


def column_classes(sections):
    """Assign a CSS class per column that sets width / nowrap; return CSS + names."""
    rules, names = [], []
    for s_i, section in enumerate(sections):
        for b_i, block in enumerate(section.get("blocks", [])):
            table = block.get("table") if block["type"] == "filterable_table" else block
            if block["type"] not in ("table", "filterable_table"):
                continue
            for c_i, col in enumerate(table["columns"]):
                if not (col.get("width") or col.get("nowrap")):
                    continue
                name = f"col-s{s_i}b{b_i}c{c_i}"
                col["_class"] = name
                names.append(name)
                body = ""
                if col.get("width"):
                    body += f" width: {col['width']};"
                if col.get("nowrap"):
                    body += " white-space: nowrap;"
                rules.append(f"    .{name} {{{body} }}")
    return rules, names


def render_cell(cell):
    """Render one cell's inner HTML."""
    if not isinstance(cell, dict):
        return rich(cell)
    parts = ""
    if "tag" in cell:
        parts = f'<span class="tag">{rich(cell["tag"])}</span>'
    elif "text" in cell:
        inner = rich(cell["text"])
        if cell.get("bold"):
            inner = f"<strong>{inner}</strong>"
        parts = link(cell["url"], inner) if cell.get("url") else inner
    if cell.get("sub"):
        sep = "\n" if cell.get("url") or not cell.get("bold") else " "
        parts += f'{sep}<span class="meta-sub">{rich(cell["sub"])}</span>'
    return parts


def render_table(table, indent, filterable=False):
    pad = " " * indent
    tid = f' id="{attr(table["id"])}"' if table.get("id") else ""
    head = "".join(
        f'\n{pad}      <th{" class=" + chr(34) + c["_class"] + chr(34) if c.get("_class") else ""}>'
        f'{rich(c["label"])}</th>'
        for c in table["columns"]
    )
    rows = []
    for row in table["rows"]:
        cat = (
            f' data-cat="{attr(row["category"])}"'
            if filterable and row.get("category")
            else ""
        )
        cells = []
        for i, cell in enumerate(row["cells"]):
            tag = "th" if (i == 0 and table.get("row_header")) else "td"
            label = attr(table["columns"][i]["label"])
            data_label = f' data-label="{label}"' if tag == "td" else ""
            cells.append(f"{pad}      <{tag}{data_label}>{render_cell(cell)}</{tag}>")
        rows.append(f"{pad}    <tr{cat}>\n" + "\n".join(cells) + f"\n{pad}    </tr>")
    return (
        f'{pad}<div class="table-wrap">\n'
        f"{pad}  <table{tid}>\n"
        f"{pad}    <thead>\n{pad}    <tr>{head}\n{pad}    </tr>\n{pad}    </thead>\n"
        f"{pad}    <tbody>\n" + "\n".join(rows) + f"\n{pad}    </tbody>\n"
        f"{pad}  </table>\n{pad}</div>"
    )


def render_block(block):
    kind = block["type"]
    if kind == "table":
        return render_table(block, 6)

    if kind == "filterable_table":
        f = block["filter"]
        total = len(block["table"]["rows"])
        buttons = [
            f'        <button type="button" class="filter-btn" data-filter="all" '
            f'aria-pressed="true">{rich(f["all_label"])}</button>'
        ] + [
            f'        <button type="button" class="filter-btn" data-filter="{attr(i["key"])}" '
            f'aria-pressed="false">{rich(i["label"])}</button>'
            for i in f["items"]
        ]
        count = f["count_template"].format(visible=total, total=total)
        return (
            '      <div class="filter-row">\n'
            f'        <div class="filter-bar" role="group" aria-label="{attr(f["aria_label"])}">\n'
            + "\n".join(buttons)
            + "\n        </div>\n"
            f'        <span class="filter-count" id="filterCount" aria-live="polite">{esc(count)}</span>\n'
            "      </div>\n\n" + render_table(block["table"], 6, filterable=True)
        )

    if kind == "code":
        return (
            '      <figure class="code">\n'
            f'        <figcaption>{esc(block["caption"])}</figcaption>\n'
            f'        <pre><code>{esc(block["content"])}</code></pre>\n'
            "      </figure>"
        )

    if kind == "bullets":
        items = "\n".join(f"        <li>{rich(i)}</li>" for i in block["items"])
        return f'      <ul class="cred-list">\n{items}\n      </ul>'

    raise ValueError(f"Unknown block type: {kind!r}")


def render_actions(items, class_name="action-bar"):
    links = "\n".join(
        "        " + link(item["url"], rich(item["label"])) for item in items
    )
    return f'<nav class="{attr(class_name)}" aria-label="Professional links">\n{links}\n      </nav>'


def render_flagship(project):
    repo = link(project["url"], rich(project["repo_label"]), "flagship-repo") if project.get("url") else ""
    repo_html = f"          {repo}\n" if repo else ""
    steps = "\n".join(
        f'          <li class="flow-step">{rich(step)}</li>' for step in project["architecture"]
    )
    specs_mode = project.get("metrics_mode") == "specs" or all(
        "baseline" not in metric for metric in project["metrics"]
    )
    if specs_mode:
        metric_headers = '<th scope="col">Measure</th><th scope="col">Spec</th><th scope="col">Context</th>'
        metrics = "\n".join(
            "            <tr>"
            f'<th scope="row">{rich(metric["label"])}</th>'
            f'<td data-label="Spec">{rich(metric.get("spec", ""))}</td>'
            f'<td data-label="Context">{rich(metric.get("context", ""))}</td>'
            "</tr>"
            for metric in project["metrics"]
        )
    else:
        metric_headers = '<th scope="col">Measure</th><th scope="col">Baseline</th><th scope="col">Result</th><th scope="col">Context</th>'
        metrics = "\n".join(
            "            <tr>"
            f'<th scope="row">{rich(metric["label"])}</th>'
            f'<td data-label="Baseline">{rich(metric.get("baseline", ""))}</td>'
            f'<td data-label="Result">{rich(metric.get("result", ""))}</td>'
            f'<td data-label="Context">{rich(metric.get("context", ""))}</td>'
            "</tr>"
            for metric in project["metrics"]
        )
    return f'''      <article class="flagship-card">
        <header class="flagship-head">
          <div><h3>{rich(project["title"])}</h3><p class="flagship-meta">{rich(project["organization"])}</p></div>
{repo_html}        </header>
        <p class="flagship-description">{rich(project["description"])}</p>
        <h4>Architecture</h4>
        <ol class="architecture-flow">{steps}
        </ol>
        <div class="flagship-table-wrap">
          <table class="flagship-metrics">
            <thead><tr>{metric_headers}</tr></thead>
            <tbody>{metrics}
            </tbody>
          </table>
        </div>
        <figure class="artifact">
          <figcaption>{rich(project["artifact_caption"])}</figcaption>
          <pre><code>{esc(project["artifact"])}</code></pre>
        </figure>
      </article>'''


def render_writing(writing):
    topics = " ".join(f'<span class="tag">{rich(tag)}</span>' for tag in writing["topics"])
    return f'''    <section class="sec writing-strip" id="writing">
      <h2>{rich(writing["title"])}</h2>
      <div class="writing-content">
        <p>{rich(writing["description"])}</p>
        <p>{link(writing["url"], rich(writing["label"]))}</p>
        <div class="writing-topics" aria-label="Writing topics">{topics}</div>
      </div>
    </section>'''


def render_profile(profile):
    return f'''    <details class="profile-drawer">
      <summary><span>profile.json</span><span class="profile-hint">Technical profile</span></summary>
      <pre><code>{esc(json.dumps(profile, indent=2, ensure_ascii=False))}</code></pre>
    </details>'''


def render_footer_item(item):
    if item.get("url"):
        return "          " + link(item["url"], rich(item["label"]))
    return f'          <span class="footer-text">{rich(item.get("text") or item.get("label"))}</span>'


# --------------------------------------------------------------------------
# Page assembly
# --------------------------------------------------------------------------
def build(cfg, css_template):
    site, brand, nav, hero = cfg["site"], cfg["brand"], cfg["nav"], cfg["hero"]
    tt = nav["theme_toggle"]
    acct = cfg.get("account") or {}

    # ---- CSS ----
    col_rules, col_names = column_classes(cfg["sections"])
    css = css_template.replace("/*{{TOKENS}}*/", css_tokens(cfg["theme"]))
    css = css.replace("/*{{COLUMN_RULES}}*/", "\n".join(col_rules))
    reset = (
        "      " + ", ".join("." + n for n in col_names)
        + " {\n        width: auto;\n        white-space: normal;\n      }"
        if col_names else ""
    )
    css = css.replace("/*{{COLUMN_RESET}}*/", reset)

    # ---- nav ----
    nav_links = "\n".join(
        f'        <a href="{attr(l["href"])}">{rich(l["label"])}</a>' for l in nav["links"]
    )
    btn = nav.get("button")
    btn_html = (
        "\n      " + link(btn["href"], rich(btn["label"]), "btn") if btn else ""
    )

    # ---- hero ----
    metrics = "\n".join(
        '        <div class="metric-card">\n'
        f'          <span class="metric-value">{rich(m["value"])}</span>\n'
        f'          <span class="metric-label">{rich(m["label"])}</span>\n'
        "        </div>"
        for m in hero["metrics"]
    )
    resume = hero.get("resume")
    resume_buttons = "\n".join(
        "        " + link(
            item["href"],
            rich(item["label"]) + f'<span class="resume-arrow" aria-hidden="true">{icon}</span>',
            "resume-link" if kind == "download" else "resume-link resume-link-secondary",
        )
        for kind, icon in (("view", "↗"), ("download", "↓"))
        if resume and resume.get(kind)
        for item in (resume[kind],)
    )
    resume_html = (
        '      <div class="hero-actions">\n'
        f'{resume_buttons}\n'
        f'        <span class="resume-meta">{esc(resume["file_size"])}</span>\n'
        '      </div>'
        if resume else ""
    )
    actions_html = render_actions(hero.get("actions", []), "action-bar hero-action-bar")
    current = hero.get("currently_building", [])
    current_html = (
        '<p class="currently-building"><span class="ui-label">Currently building</span> '
        + " · ".join(
            link(item["url"], rich(item["label"])) if item.get("url") else rich(item["label"])
            for item in current
        )
        + "</p>"
        if current else ""
    )
    flagship_html = "\n".join(render_flagship(p) for p in cfg.get("flagship_projects", []))
    flagship_section = (
        f'''    <section class="sec flagship-section" id="flagships">
      <h2>{rich(cfg.get("flagship_title", "Flagship systems"))}</h2>
      <div class="flagship-list">
{flagship_html}
      </div>
    </section>'''
        if flagship_html else ""
    )

    # ---- sections ----
    sections = []
    for s in cfg["sections"]:
        blocks = "\n\n".join(render_block(b) for b in s["blocks"])
        section_tags = " ".join(
            f'<span class="tag">{rich(tag)}</span>' for tag in s.get("tags", [])
        )
        section_tags_html = (
            f'\n      <div class="section-tags" aria-label="Section tags">{section_tags}</div>'
            if section_tags else ""
        )
        sections.append(
            f'    <!-- SECTION: {esc(s["title"].upper())} -->\n'
            f'    <section class="sec" id="{attr(s["id"])}">\n'
            f'      <h2>{rich(s["title"])}</h2>{section_tags_html}\n\n{blocks}\n    </section>'
        )

    # ---- footer ----
    cols = []
    for col in cfg["footer"]["columns"]:
        items = "\n".join(render_footer_item(i) for i in col["items"])
        cols.append(
            '        <div class="footer-col">\n'
            f'          <span class="footer-head">{rich(col["heading"])}</span>\n{items}\n        </div>'
        )

    # ---- JS config (values are JSON-encoded, "</" escaped for safety) ----
    js_cfg = json.dumps(
        {
            "storageKey": site["theme_storage_key"],
            "countTemplate": next(
                (b["filter"]["count_template"]
                 for s in cfg["sections"] for b in s["blocks"]
                 if b["type"] == "filterable_table"),
                "Showing {visible} of {total}",
            ),
        }
    ).replace("</", "<\\/")

    banner_lines = ["<!--"]
    for key, label in (("name", "Account"), ("email", "Email")):
        value = acct.get(key)
        if value and str(value).strip():
            banner_lines.append(f"  {label} : {esc(str(value).strip())}")
    banner_lines.extend((
        "  Generated by build.py from content.yaml — edit the YAML, not this file.",
        "-->",
    ))
    banner = "\n".join(banner_lines) + "\n"

    return f"""<!DOCTYPE html>
{banner}<html lang="{attr(site['lang'])}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(site['title'])}</title>
  <meta name="description" content="{attr(site['description'])}" />
  <meta property="og:title" content="{attr(site.get('og_title', site['title']))}" />
  <meta property="og:description" content="{attr(site.get('og_description', site['description']))}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{attr(site.get('url', ''))}" />
  {f'<meta property="og:image" content="{attr(site["og_image"])}" />' if site.get('og_image') else '<!-- TODO: Add a static preview image and set site.og_image. -->'}
  <meta name="twitter:card" content="summary_large_image" />

  <!-- Inline SVG favicon built from the light/dark theme colours in content.yaml -->
  <link rel="icon" type="image/svg+xml" href="{favicon_href(cfg)}" />

  <!-- Web font -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="{attr(site['fonts_stylesheet'])}" rel="stylesheet" />

  <!-- Apply saved theme before first paint to prevent FOUC -->
  <script>
    (function () {{
      try {{
        if (localStorage.getItem({json.dumps(site['theme_storage_key'])}) === 'dark') {{
          document.documentElement.setAttribute('data-theme', 'dark');
        }}
      }} catch (e) {{}}
    }})();
  </script>

  <style>
{css.rstrip()}
  </style>
</head>
<body id="top">

  <!-- TOP NAVIGATION -->
  <header class="nav">
    <a class="wordmark" href="#top" aria-label="{attr(brand['home_aria_label'])}">
{logo_svg(brand['logo_polygons'], 6)}
      <span>{esc(brand['text'])}</span>
    </a>

    <div class="nav-right">
      <nav class="nav-links" aria-label="{attr(nav['aria_label'])}">
{nav_links}
      </nav>

      <button class="theme-toggle" id="themeToggle" type="button" aria-label="{attr(tt['aria_label'])}">
        <span aria-hidden="true">
          <span class="only-light">{esc(tt['icon_light'])}</span>
          <span class="only-dark">{esc(tt['icon_dark'])}</span>
        </span>
        {esc(tt['prefix'])}
        <span class="only-light">{esc(tt['label_light'])}<span class="sr-only">{esc(tt['sr_light'])}</span></span>
        <span class="only-dark">{esc(tt['label_dark'])}<span class="sr-only">{esc(tt['sr_dark'])}</span></span>
      </button>
{btn_html}
    </div>
  </header>

  <!-- EDITORIAL GRID MAIN -->
  <main>

    <!-- HERO -->
    <header class="page-head">
      <span class="eyebrow">{esc(hero['eyebrow'])}</span>
      <h1>{rich(hero['title'])}</h1>
      <p class="lede">
        {rich(hero['lede'])}
      </p>
{current_html}
{resume_html}
{actions_html}

      <div class="metrics-strip" aria-label="{attr(hero['metrics_aria_label'])}">
{metrics}
      </div>

      <div class="notice">
        {rich(hero['notice'])}
      </div>
    </header>

{flagship_section}

{chr(10).join(chr(10) + s + chr(10) for s in sections).strip(chr(10))}
{chr(10) + render_writing(cfg['writing']) if cfg.get('writing') else ''}
{chr(10) + render_profile(cfg['profile']) if cfg.get('profile') else ''}

  </main>

  <!-- FOOTER -->
  <footer class="footer">
    <div class="footer-main">
      <a class="wordmark" href="#top" aria-label="{attr(brand['top_aria_label'])}">
{logo_svg(brand['logo_polygons'], 8)}
        <span>{esc(brand['text'])}</span>
      </a>

      <div class="footer-cols">
{chr(10).join(cols)}
      </div>
{render_actions(cfg['footer'].get('actions', []), 'action-bar footer-action-bar') if cfg['footer'].get('actions') else ''}
    </div>

    <div class="footer-copy">{esc(cfg['footer']['copyright'])}</div>
  </footer>

  <script>
    (function () {{
      'use strict';
      var CONFIG = {js_cfg};

      /* 1. Light / Dark Theme Toggle (localStorage + View Transitions) */
      var root = document.documentElement;
      var themeBtn = document.getElementById('themeToggle');

      function toggleTheme() {{
        var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
        var apply = function () {{
          if (next === 'dark') {{
            root.setAttribute('data-theme', 'dark');
          }} else {{
            root.removeAttribute('data-theme');
          }}
          try {{
            localStorage.setItem(CONFIG.storageKey, next);
          }} catch (e) {{}}
        }};

        if (typeof document.startViewTransition === 'function') {{
          document.startViewTransition(apply);
        }} else {{
          apply();
        }}
      }}

      if (themeBtn) {{
        themeBtn.addEventListener('click', toggleTheme);
      }}

      /* 2. Accessible Project Category Filter (aria-pressed + live count) */
      var filterButtons = document.querySelectorAll('.filter-btn');
      var projectRows = document.querySelectorAll('#projectsTable tbody tr');
      var filterCount = document.getElementById('filterCount');
      var totalCount = projectRows.length;

      filterButtons.forEach(function (btn) {{
        btn.addEventListener('click', function () {{
          var selected = btn.getAttribute('data-filter');
          var visible = 0;

          filterButtons.forEach(function (b) {{
            b.setAttribute('aria-pressed', String(b === btn));
          }});

          projectRows.forEach(function (row) {{
            var show = selected === 'all' || row.getAttribute('data-cat') === selected;
            row.classList.toggle('is-hidden', !show);
            if (show) visible += 1;
          }});

          if (filterCount) {{
            filterCount.textContent = CONFIG.countTemplate
              .replace('{{visible}}', visible)
              .replace('{{total}}', totalCount);
          }}
        }});
      }});
    }})();
  </script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description="Regenerate index.html from content.yaml")
    ap.add_argument("-c", "--content", default=HERE / "content.yaml")
    ap.add_argument("-o", "--output", default=HERE / "index.html")
    ap.add_argument("-s", "--style", default=HERE / "style.template.css")
    args = ap.parse_args()

    cfg = yaml.safe_load(Path(args.content).read_text(encoding="utf-8"))
    css_template = Path(args.style).read_text(encoding="utf-8")

    # NOTE: the filterable table id is hard-wired in the JS ("projectsTable").
    # Make sure the filterable table in content.yaml keeps that id.
    Path(args.output).write_text(build(cfg, css_template), encoding="utf-8")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()

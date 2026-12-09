# Maintaining the Proof-of-Work Hub

## Edit portfolio content

`content.yaml` is the source of truth for the page. Update the hero, actions, metrics, project archive, flagship systems, writing topics, or profile data there. Keep repository links on their exact project paths and use only verified project facts.

Each flagship entry includes an architecture list, metrics rows, and an artifact snippet. Mark illustrative snippets as such and use placeholders when project-specific values are not available.

## Rebuild and verify

From the repository root, run:

```sh
uv run python build.py
uv run python -m unittest discover -s tests -v
```

The build regenerates `index.html`; edit the YAML and renderer/styles rather than hand-editing generated markup. Open `index.html` in a browser to inspect the light and dark themes and narrow layouts.

## Configure a social preview image

No suitable preview image is currently in the repository. When an approved static image is available, add its path to `site.og_image` in `content.yaml` and rebuild. The generated head will then include the OpenGraph image metadata.

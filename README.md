# Document visualiser

A local Claude Code plugin that turns a Markdown document into a source-linked dashboard. Claude selects a structured JSON overview; the bundled Python renderer validates it and generates a self-contained HTML file with tabs, tables, charts and source links.

```text
Markdown → Claude selects JSON → source checks → fixed renderer → local dashboard
                                      └─ invalid → repair or report failure
```

## Install and use

Requires Claude Code and Python 3.9 or newer. Load this local checkout for a Claude Code session:

```sh
claude --plugin-dir /path/to/doc-visualiser/plugins/visualise
```

In that session, run `/visualise:visualise /absolute/path/to/document.md`. You can specify an output path and ask it not to open a browser. The plugin writes a JSON proposal and an HTML view locally; the HTML works offline. The model provider may receive the source content during generation, so use only documents appropriate for that provider and keep sensitive output local.

To render a proposal directly, use the version 1 JSON format in `plugins/visualise/skills/visualise/SKILL.md`:

```sh
python3 plugins/visualise/bin/render.py /path/to/proposal.json /path/to/view.html
python3 -m unittest discover -s tests -v
```

## What the checks mean

The renderer checks that numeric tokens occur in the cited sections, quotations and diagrams match source text, and selected table rows and source totals match a source table. Multiple referenced sections are available under the source disclosure on a block. Markdown tables must use simple pipe-delimited syntax and section headings must be unique.

These checks do **not** prove that a number is attached to the right subject, that a paraphrase or chart is accurate, or that the overview includes all important context. The result is an incomplete overview, not an operational checklist or substitute for reviewing the original.

## Licence notes

This plugin is released under the [MIT License](LICENSE), copyright 2026 Facets Cloud. The renderer uses the Python standard library and bundles no third-party runtime packages. Python itself is distributed under the Python Software Foundation licence; Claude Code and any source documents have their own terms.

## Install from the marketplace

```sh
claude plugin marketplace add Facets-cloud/visualise-plugin
claude plugin install visualise@visualise-plugin --scope user
codex plugin marketplace add Facets-cloud/visualise-plugin
codex plugin add visualise@visualise-plugin
```

For Codex, invoke the installed `visualise:visualise` skill in a new session.

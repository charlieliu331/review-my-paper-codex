# Review My Paper for Codex

Codex marketplace wrapper for `reviewing-my-paper`, adapted from
[`pengyizhou/claude-plugins`](https://github.com/pengyizhou/claude-plugins).

The plugin reviews the user's own academic manuscript PDF, uses
`$academic-research-suite` for the structured reviewer-panel workflow when
available, renders figures/pages for visual figure-table review, and produces
an annotated PDF with color-coded review findings.

## Contents

- `plugins/reviewing-my-paper/` - Codex plugin root.
- `plugins/reviewing-my-paper/skills/reviewing-my-paper/SKILL.md` - Codex skill instructions.
- `plugins/reviewing-my-paper/skills/reviewing-my-paper/annotate_pdf.py` - PyMuPDF annotation helper.
- `.agents/plugins/marketplace.json` - Codex marketplace entry.

## Requirements

- Codex CLI/Desktop with plugin support.
- Python 3.
- `$academic-research-suite` for the full reviewer-panel workflow.
- PyMuPDF for text extraction, page rendering, and PDF annotation.

Install the Codex-native Academic Research Suite skill:

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo Imbad0202/academic-research-skills-codex \
  --path skills/academic-research-suite
```

Restart Codex after installing the skill.

## Install This Plugin

```bash
codex plugin marketplace add https://github.com/charlieliu331/review-my-paper-codex
codex plugin add reviewing-my-paper@reviewing-my-paper-marketplace
```

Restart Codex, then use:

```text
review my paper /path/to/paper.pdf
```

or:

```text
reviewing-my-paper:reviewing-my-paper for /path/to/paper.pdf
```

## Notes

This repository is a Codex adaptation of upstream `reviewing-my-paper` v1.2.0.
The original Claude plugin is MIT licensed and authored by Peng Yizhou.

The v1.2 workflow includes Figure & Table Review. A correct run must render and
inspect figures/pages; do not replace this with a smoke test or text-only
approximation.

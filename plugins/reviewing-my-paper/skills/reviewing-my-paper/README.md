# reviewing-my-paper (plugin)

Multi-lens review of your **own** academic paper → annotated PDF.

## Requirements

- Python 3 on PATH (PyMuPDF is auto-installed into a venv by the skill if missing).
- `$academic-research-suite` installed in Codex for the full reviewer-panel workflow.

`$academic-research-suite` is the Codex-native sibling distribution of
[`academic-research-skills`](https://github.com/Imbad0202/academic-research-skills).

## What it does

Seven review lenses + adversarial self-verification, delivered as a color-coded annotated PDF:

| Lens | Purpose |
|------|---------|
| Peer review | EIC + methodology/domain/perspective reviewers + Devil's Advocate via `$academic-research-suite` reviewer routing |
| Citation check | every reference web-verified; VERIFIED / SUSPECT / NOT_FOUND |
| Argument flow | motivation → method → claim chain, overclaims |
| English discourse and terminology | CARS moves, topic sentences, cohesion, undefined jargon, term drift, replacement wording |
| Figure and table review | render figures/pages to PNG; check mismatch, claim justification, design/readability, and protocol-compatible baselines |
| Copy-edit | genuine grammar/prose errors (ignores extraction artifacts) |

The v1.2 workflow requires actual visual inspection of rendered figures/pages.
Do not replace Lens 6 with a smoke test or text-only approximation.

## Usage

```
review my paper /path/to/paper.pdf
```

or `reviewing-my-paper:reviewing-my-paper`.

The skill (`skills/reviewing-my-paper/SKILL.md`) documents the full pipeline; `annotate_pdf.py` is the reusable annotation tool.

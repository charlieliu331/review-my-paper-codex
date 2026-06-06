---
name: reviewing-my-paper
description: Use when the user asks you to review, critique, proofread, or give feedback on their own academic paper or manuscript (usually a PDF), or to mark up review comments directly on the paper.
---

# Reviewing My Paper

## Overview

A multi-lens review pipeline for the user's **own** academic paper that ends in an **annotated PDF** (highlights + sticky notes), not just prose feedback. It layers five independent lenses and **cross-checks** findings before presenting results, so weaker points are downgraded or dropped if evidence is weak.

## When to Use

- "Review / critique / give feedback on my paper", "mark up my PDF", "proofread my manuscript".
- The artifact is the user's own paper (be a constructive reviewer, not a gatekeeper).
- Not for reviewing someone else's paper for a venue. Focus on improving the user's own manuscript.

## Pipeline

Run these in order. Lenses 3–6 are independent. When
`$academic-research-suite` is installed, use its
`ars/academic-paper-reviewer/WORKFLOW.md` reviewer panel for Phase 2 and
`ars-reviewer`-style routing for calibrated peer review.

| # | Phase | How |
|---|-------|-----|
| 0 | **Extract text** | PyMuPDF (see Environment). Save to `paper_text.txt` with page markers. Large PDFs: don't read all pages eagerly. |
| 1 | **Field analysis** | Identify discipline, method type, and *target venue* context to calibrate standards. |
| 2 | **Multi-perspective review** | Prefer `$academic-research-suite` paper-reviewer routing (`ars/academic-paper-reviewer/WORKFLOW.md`): field analyst, EIC, methodology reviewer, domain reviewer, perspective reviewer, Devil's Advocate, and editorial synthesis. If unavailable, generate the same angles inline. |
| 3 | **Citation check** | Validate references via web search when possible; classify each citation as VERIFIED / SUSPECT / NOT_FOUND with concise notes and metadata. |
| 4 | **Argument / logical flow** | Motivation→method→claim chain, claim-evidence alignment, overclaims, non-sequiturs. |
| 5 | **Academic-English discourse flow** | Check conventions: general→specific, topic-sentence-first structure, section openers, signposting, cohesion. |
| 6 | **Grammar / copy-edit** | Genuine prose issues only; ignore PDF extraction artifacts. |
| 7 | **Findings consolidation** | Merge, reconcile conflicts, and avoid unsupported factual claims. |
| 8 | **Annotate the PDF** | Build a findings JSON and run `annotate_pdf.py` (see Tool). |
| 9 | **Deliver** | Return annotated PDF + concise summary + prioritized fix list. |

## Environment

PDF tooling is often missing. If `pdftoppm`/`pymupdf` are absent:
```bash
python3 -m venv /tmp/pdfvenv && /tmp/pdfvenv/bin/pip install pymupdf
```
Extract text:
```python
import fitz; doc = fitz.open("paper.pdf")
open("paper_text.txt","w").write("".join(
    f"\n===== PAGE {i+1} =====\n"+p.get_text() for i,p in enumerate(doc)))
```

## Tool: annotate_pdf.py

Findings JSON = list of `{ "page": <1-based>, "anchor": "<short unique text>", "severity": "<critical|major|minor|strength|copyedit|clarify>", "note": "<comment>" }`.
```bash
/tmp/pdfvenv/bin/python annotate_pdf.py --src paper.pdf --findings findings.json
```
It highlights the anchor, adds a popup + comment icon, color-codes by severity, and prints FOUND/MISSED.

## Annotation conventions

- **Color = severity:** 🔴 critical · 🟠 major · 🔵 minor/clarify · 🟢 strength · 🟣 copy-edit.
- Tag each note with its lens, e.g. `[Method - MAJOR]`, `[Flow - MINOR]`, `[Copy-edit]`.
- **Version output filenames** (`_v2`, `_v3`…) so previous annotations are preserved.

## Direct usage

```text
review my paper /path/to/paper.pdf
```

Or invoke the skill directly:

```text
reviewing-my-paper:reviewing-my-paper
```

### Academic Research Suite integration

Use the installed Codex skill `$academic-research-suite` for the reviewer-panel
portion of this workflow. It is the Codex-native sibling distribution of
`academic-research-skills` and vendors the upstream `academic-paper-reviewer`
workflow, agents, references, and shared handoff schemas.

If `$academic-research-suite` is unavailable, continue with this skill's
self-contained review workflow and clearly note the reduced reviewer-panel depth.

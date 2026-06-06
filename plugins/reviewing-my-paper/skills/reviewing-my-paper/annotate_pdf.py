#!/usr/bin/env python3
"""Annotate a paper PDF with review findings as highlights + sticky notes.

Reusable tool for the `reviewing-my-paper` skill. Reads a findings JSON and
writes an annotated copy of the PDF: each finding becomes a colored highlight
over an anchor phrase plus a popup note carrying the full comment, and a
visible comment icon at the same spot.

Usage:
    python annotate_pdf.py --src paper.pdf --findings findings.json
    python annotate_pdf.py --src paper.pdf --findings findings.json --out reviewed.pdf

findings.json is a list of objects:
    {"page": 6,                 # 1-based page number
     "anchor": "72.65",         # exact text to locate on that page (short + unique)
     "severity": "major",       # critical|major|minor|strength|copyedit|clarify
     "note": "..."}             # the review comment shown in the popup

Notes:
- Pick SHORT, UNIQUE anchors (a number, a heading, a 2-4 word phrase). Long
  multi-line phrases often fail because PDF text wraps across columns/lines.
- Drop-caps (a large initial letter) break the first word: anchor a few words in.
- If an anchor isn't found, the note is dropped as a margin sticky note and
  reported under MISSED so you can retarget it.
- Output filename auto-versions (_v2, _v3, ...) if the target exists, which also
  sidesteps PDF-viewer caching of a same-named file.
"""
import argparse, json, os, sys

try:
    import fitz  # PyMuPDF
except ImportError:
    sys.exit("PyMuPDF not installed. Run: python -m venv /tmp/pdfvenv && "
             "/tmp/pdfvenv/bin/pip install pymupdf  (then use that python)")

# severity -> RGB highlight color
COLORS = {
    "critical": (0.96, 0.55, 0.55),  # red
    "major":    (1.00, 0.80, 0.35),  # orange
    "minor":    (0.60, 0.80, 1.00),  # blue
    "clarify":  (0.60, 0.80, 1.00),  # blue
    "strength": (0.65, 0.88, 0.65),  # green
    "copyedit": (0.80, 0.70, 0.95),  # purple
}


def versioned(path):
    if not os.path.exists(path):
        return path
    base, ext = os.path.splitext(path)
    n = 2
    while os.path.exists(f"{base}_v{n}{ext}"):
        n += 1
    return f"{base}_v{n}{ext}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--findings", required=True, help="JSON list of findings")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    findings = json.load(open(args.findings))
    out = args.out or args.src.replace(".pdf", "_reviewed.pdf")
    out = versioned(out)

    doc = fitz.open(args.src)
    found, missed = [], []
    for f in findings:
        pno = int(f["page"]) - 1
        if not (0 <= pno < doc.page_count):
            missed.append(f"page {f['page']} out of range | {f['anchor']!r}")
            continue
        page = doc[pno]
        color = COLORS.get(f.get("severity", "major").lower(), COLORS["major"])
        note = f["note"]
        rects = page.search_for(f["anchor"])
        label = f"p{f['page']} | {f['anchor']!r}"
        if not rects:
            missed.append(label)
            ta = page.add_text_annot(fitz.Point(40, 60), note)
            ta.set_info(title="Peer Review"); ta.update()
            continue
        use = rects[:3]
        hl = page.add_highlight_annot(use)
        hl.set_colors(stroke=color)
        hl.set_info(title="Peer Review", content=note)
        hl.update()
        ta = page.add_text_annot(fitz.Point(use[0].x0, use[0].y0), note)
        ta.set_info(title="Peer Review"); ta.update()
        found.append(f"{label} ({len(use)} rect)")

    doc.save(out, garbage=4, deflate=True)
    print("SAVED:", out)
    print(f"\nFOUND ({len(found)}):")
    for x in found:
        print("  +", x)
    print(f"\nMISSED ({len(missed)}):")
    for x in missed:
        print("  -", x)


if __name__ == "__main__":
    main()

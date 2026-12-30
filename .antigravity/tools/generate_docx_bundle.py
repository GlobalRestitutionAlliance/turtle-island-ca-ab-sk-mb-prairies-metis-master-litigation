#!/usr/bin/env python3
"""
Reusable Markdown-to-DOCX Formal Legal Bundle Generator — Prairie Metis Master Litigation.
Converts every substantive .md draft in 01_Pleadings_and_Complaints .. 09_Enforcement_and_Restitution
into a formatted .docx counterpart with counsel-review banner, formal serif typography,
and structured Markdown tables. Zero content fabrication.
"""
from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor

REPO_ROOT = Path(__file__).resolve().parents[2]
LIT_DIRS = [
    "01_Pleadings_and_Complaints",
    "02_Discovery_and_Evidentiary",
    "04_Motions_and_Briefs",
    "05_International_Tribunals",
    "07_Strategic_Doctrines_and_Red_Team",
    "08_Trial_and_Appellate_Prep",
    "09_Enforcement_and_Restitution",
]


def add_inline_formatted(paragraph, text: str, base_size: float = 10.0) -> None:
    """Render simple **bold**, *italic*, and `code` inline markdown spans."""
    pattern = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            r = paragraph.add_run(text[pos : m.start()])
            r.font.name = "Georgia"
            r.font.size = Pt(base_size)
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            r = paragraph.add_run(tok[2:-2])
            r.bold = True
            r.font.name = "Georgia"
            r.font.size = Pt(base_size)
        elif tok.startswith("`") and tok.endswith("`"):
            r = paragraph.add_run(tok[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(max(base_size - 1.0, 8.0))
        else:
            r = paragraph.add_run(tok[1:-1])
            r.italic = True
            r.font.name = "Georgia"
            r.font.size = Pt(base_size)
        pos = m.end()
    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        r.font.name = "Georgia"
        r.font.size = Pt(base_size)


def md_to_docx(md_path: Path, docx_path: Path) -> None:
    doc = Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.85)
        sec.bottom_margin = Inches(0.85)
        sec.left_margin = Inches(0.9)
        sec.right_margin = Inches(0.9)

    banner = doc.add_paragraph()
    banner.alignment = WD_ALIGN_PARAGRAPH.CENTER
    br = banner.add_run(
        "DRAFT FOR QUALIFIED COUNSEL REVIEW ONLY — NOT FILED — STATUS: SCAFFOLD / PHASE H GATE REQUIRED"
    )
    br.bold = True
    br.font.name = "Georgia"
    br.font.size = Pt(8.0)
    br.font.color.rgb = RGBColor(0x8B, 0x00, 0x00)

    lines = md_path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped or stripped == "---":
            i += 1
            continue
        if stripped.startswith("|") and i + 1 < len(lines) and lines[i + 1].strip().startswith("|"):
            # Markdown table block
            tbl_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i].strip())
                i += 1
            rows_parsed = []
            for tl in tbl_lines:
                cells = [c.strip() for c in tl.strip("|").split("|")]
                if all(re.match(r"^:?-{2,}:?$", c) for c in cells if c):
                    continue
                rows_parsed.append(cells)
            if rows_parsed:
                ncols = max(len(r) for r in rows_parsed)
                table = doc.add_table(rows=len(rows_parsed), cols=ncols)
                table.style = "Light Grid Accent 1"
                for ri, rvals in enumerate(rows_parsed):
                    for ci in range(ncols):
                        val = rvals[ci] if ci < len(rvals) else ""
                        cell = table.rows[ri].cells[ci]
                        cell.text = ""
                        cp = cell.paragraphs[0]
                        cr = cp.add_run(re.sub(r"[`*]", "", val))
                        cr.font.name = "Georgia"
                        cr.font.size = Pt(8.0)
                        if ri == 0:
                            cr.bold = True
            continue
        if stripped.startswith("# "):
            p = doc.add_heading("", level=1)
            r = p.add_run(stripped[2:].strip())
            r.font.name = "Georgia"
            r.font.size = Pt(14)
        elif stripped.startswith("## "):
            p = doc.add_heading("", level=2)
            r = p.add_run(stripped[3:].strip())
            r.font.name = "Georgia"
            r.font.size = Pt(11.5)
        elif stripped.startswith("### "):
            p = doc.add_heading("", level=3)
            r = p.add_run(stripped[4:].strip())
            r.font.name = "Georgia"
            r.font.size = Pt(10.5)
        elif stripped.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.35)
            add_inline_formatted(p, stripped[2:].strip(), base_size=9.0)
        elif re.match(r"^[-*]\s+", stripped):
            p = doc.add_paragraph(style="List Bullet")
            add_inline_formatted(p, re.sub(r"^[-*]\s+", "", stripped), base_size=9.5)
        elif re.match(r"^\d+\.\s+", stripped):
            p = doc.add_paragraph(style="List Number")
            add_inline_formatted(p, re.sub(r"^\d+\.\s+", "", stripped), base_size=9.5)
        else:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(4)
            add_inline_formatted(p, stripped, base_size=9.5)
        i += 1

    footer_p = doc.add_paragraph()
    footer_p.paragraph_format.space_before = Pt(12)
    fr = footer_p.add_run(
        f"Source Markdown: {md_path.name} | GlobalRestitutionAlliance/turtle-island-ca-ab-sk-mb-prairies-metis-master-litigation | "
        "No docket number, court seal, or counsel signature asserted prior to Phase H review."
    )
    fr.italic = True
    fr.font.name = "Georgia"
    fr.font.size = Pt(7.5)
    doc.save(str(docx_path))


def main() -> int:
    count = 0
    for dname in LIT_DIRS:
        d = REPO_ROOT / dname
        if not d.exists():
            continue
        for md in sorted(d.glob("*.md")):
            if md.name.endswith("_Scaffold.md"):
                continue
            out = md.with_suffix(".docx")
            md_to_docx(md, out)
            count += 1
            print(f"[DOCX] {dname}/{out.name}")
    print(f"Generated {count} DOCX litigation bundles.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

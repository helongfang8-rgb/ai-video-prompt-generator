#!/usr/bin/env python3
"""Convert structured AI video prompt content into a Word document."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.enum.section import WD_ORIENT
    from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
    from docx.enum.text import WD_BREAK, WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor
except ImportError as exc:
    raise SystemExit(
        "Missing dependency: python-docx. Run with the Codex bundled Python runtime or install python-docx."
    ) from exc


FORBIDDEN_TERMS = [
    "Skill",
    "Codex",
    "工作流搭建",
    "调用说明",
    "自动化说明",
    "如何创建 Skill",
    "我是一个 Skill",
    "请使用本 Skill",
    "references",
    "scripts",
    "assets",
    "prompt engineering",
    "给模型看的内部规则",
]

DEFAULT_SECTIONS = [
    "00 新手执行路线图",
    "01 项目基础信息",
    "02 剧本解析与故事核",
    "03 全片统一总控要求",
    "04 角色资产提示词",
    "05 道具资产提示词",
    "06 场景资产提示词",
    "07 视觉符号系统",
    "08 故事板模块",
    "09 镜头拆分表",
    "10 每镜头关键帧",
    "11 图生视频运动提示词",
    "12 声音、字幕、屏幕文字与后期方案",
    "13 工具适配表",
    "14 失败修复表",
    "15 文件命名规范与团队执行清单",
]


def slugify_filename(name: str) -> str:
    cleaned = re.sub(r"[\\/:*?\"<>|]+", "_", name).strip(" ._")
    cleaned = re.sub(r"\s+", "", cleaned)
    return cleaned[:80] or "未命名项目"


def resolve_output_dirs(base_outdir: Path, bundle_dir: str | None) -> tuple[Path, Path]:
    root = base_outdir / slugify_filename(bundle_dir) if bundle_dir else base_outdir
    deliverables = root
    source_markdown = root / "source_markdown"
    return deliverables, source_markdown


def shade_cell(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_border(cell, color: str = "D9DEE7") -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = tc_pr.first_child_found_in("w:tcBorders")
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tc_pr.append(borders)
    for edge in ("top", "left", "bottom", "right"):
        tag = f"w:{edge}"
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "8")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)


def set_repeat_table_header(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_cell_margins(cell, top: int = 90, start: int = 120, bottom: int = 90, end: int = 120) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin_name, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin_name}"))
        if node is None:
            node = OxmlElement(f"w:{margin_name}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def add_bookmark(paragraph, name: str, bookmark_id: int) -> None:
    start = OxmlElement("w:bookmarkStart")
    start.set(qn("w:id"), str(bookmark_id))
    start.set(qn("w:name"), name)
    end = OxmlElement("w:bookmarkEnd")
    end.set(qn("w:id"), str(bookmark_id))
    paragraph._p.insert(0, start)
    paragraph._p.append(end)


def add_hyperlink(paragraph, text: str, anchor: str):
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("w:anchor"), anchor)
    run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "2563EB")
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    r_pr.append(color)
    r_pr.append(underline)
    run.append(r_pr)
    text_element = OxmlElement("w:t")
    text_element.text = text
    run.append(text_element)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def set_default_styles(doc: Document) -> None:
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Microsoft YaHei"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.18

    for style_name, size, color in [
        ("Title", 24, "0F172A"),
        ("Heading 1", 17, "0F172A"),
        ("Heading 2", 13.5, "1E3A8A"),
        ("Heading 3", 11.5, "334155"),
    ]:
        style = styles[style_name]
        style.font.name = "Microsoft YaHei"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(8)
        style.paragraph_format.space_after = Pt(5)


def configure_page(doc: Document) -> None:
    section = doc.sections[0]
    section.orientation = WD_ORIENT.PORTRAIT
    section.top_margin = Cm(1.6)
    section.bottom_margin = Cm(1.6)
    section.left_margin = Cm(1.8)
    section.right_margin = Cm(1.8)


def add_prompt_box(doc: Document, text: str, label: str | None = None) -> None:
    table = doc.add_table(rows=2, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    shade_cell(cell, "1E3A8A")
    set_cell_border(cell, "1E3A8A")
    set_cell_margins(cell, 80, 120, 80, 120)
    header = cell.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.LEFT
    title = label or "提示词复制区"
    header_run = header.add_run(f"{title}：复制下面内容，粘贴到对应生成工具")
    header_run.bold = True
    header_run.font.name = "Microsoft YaHei"
    header_run._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    header_run.font.size = Pt(9.5)
    header_run.font.color.rgb = RGBColor.from_string("FFFFFF")

    cell = table.cell(1, 0)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
    shade_cell(cell, "F8FAFC")
    set_cell_border(cell, "1E3A8A")
    set_cell_margins(cell, 120, 140, 120, 140)
    paragraph = cell.paragraphs[0]
    paragraph.style = doc.styles["Normal"]
    run = paragraph.add_run(text.strip())
    run.font.name = "Consolas"
    # 统一所有字体槽为 Consolas，消除混合字体导致的复制粘贴错乱
    rFonts = run._element.rPr.find(qn("w:rFonts"))
    if rFonts is not None:
        rFonts.set(qn("w:eastAsia"), "Consolas")
        rFonts.set(qn("w:cs"), "Consolas")
    run.font.size = Pt(9.5)
    doc.add_paragraph()


def add_markdown_table(doc: Document, lines: list[str]) -> None:
    rows = []
    for line in lines:
        stripped = line.strip()
        if not stripped.startswith("|") or not stripped.endswith("|"):
            continue
        parts = [part.strip() for part in stripped.strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", part or "") for part in parts):
            continue
        rows.append(parts)
    if not rows:
        return
    cols = max(len(row) for row in rows)
    table = doc.add_table(rows=len(rows), cols=cols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(rows):
        for c_idx in range(cols):
            cell = table.cell(r_idx, c_idx)
            cell.text = row[c_idx] if c_idx < len(row) else ""
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_border(cell)
            set_cell_margins(cell)
            if r_idx == 0:
                shade_cell(cell, "DBEAFE")
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.bold = True
        if r_idx == 0:
            set_repeat_table_header(table.rows[r_idx])


def find_sections(markdown: str) -> list[str]:
    sections = []
    for line in markdown.splitlines():
        match = re.match(r"^##\s+(\d{2}\s+.+)$", line.strip())
        if match:
            sections.append(match.group(1))
    return sections or DEFAULT_SECTIONS


def add_navigation(doc: Document, sections: list[str]) -> None:
    heading = doc.add_heading("快速导航菜单", level=1)
    add_bookmark(heading, "nav", 1)
    intro = doc.add_paragraph()
    intro.add_run("建议阅读顺序：先看 00 新手执行路线图，再按资产、故事板、关键帧、图生视频、声音后期的顺序执行。").bold = True
    table = doc.add_table(rows=len(sections) + 1, cols=2)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    headers = ["编号", "章节"]
    for c_idx, header in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.text = header
        shade_cell(cell, "1E3A8A")
        set_cell_border(cell, "1E3A8A")
        set_cell_margins(cell)
        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.color.rgb = RGBColor.from_string("FFFFFF")
    for idx, title in enumerate(sections, start=1):
        row = table.rows[idx]
        number = title.split(" ", 1)[0]
        label = title.split(" ", 1)[1] if " " in title else title
        row.cells[0].text = number
        add_hyperlink(row.cells[1].paragraphs[0], label, f"sec_{number}")
        for cell in row.cells:
            set_cell_border(cell)
            set_cell_margins(cell)
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def add_return_link(doc: Document) -> None:
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_hyperlink(paragraph, "返回快速导航菜单", "nav")


def add_markdown(doc: Document, markdown: str) -> None:
    lines = markdown.splitlines()
    sections = find_sections(markdown)
    bookmark_id = 10
    in_code = False
    code_lines: list[str] = []
    table_lines: list[str] = []
    skip_nav_table = False
    last_content_line = ""

    def flush_table() -> None:
        nonlocal table_lines
        if table_lines:
            if not skip_nav_table:
                add_markdown_table(doc, table_lines)
            table_lines = []

    for raw in lines:
        line = raw.rstrip()
        if line.strip().startswith("```"):
            flush_table()
            if in_code:
                label = None
                if any(keyword in last_content_line for keyword in ("复制区", "Prompt", "提示词", "负面词")):
                    label = last_content_line.rstrip("：:")
                add_prompt_box(doc, "\n".join(code_lines), label)
                code_lines = []
                in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_lines.append(line)
            continue
        if line.startswith("## 快速导航菜单"):
            skip_nav_table = True
            continue
        if skip_nav_table and line.startswith("## "):
            skip_nav_table = False
        if line.strip().startswith("|") and line.strip().endswith("|"):
            table_lines.append(line)
            continue
        flush_table()

        if not line.strip():
            continue

        if line.startswith("# "):
            if line[2:].strip() == "AI 视频提示词生产模板":
                continue
            doc.add_paragraph(line[2:].strip(), style="Title")
            last_content_line = line[2:].strip()
            continue
        if line.startswith("## "):
            title = line[3:].strip()
            if title == "快速导航菜单":
                continue
            paragraph = doc.add_heading(title, level=1)
            match = re.match(r"^(\d{2})\s+", title)
            if match:
                add_bookmark(paragraph, f"sec_{match.group(1)}", bookmark_id)
                bookmark_id += 1
                add_return_link(doc)
            last_content_line = title
            continue
        if line.startswith("### "):
            doc.add_heading(line[4:].strip(), level=2)
            last_content_line = line[4:].strip()
            continue
        if line.startswith("#### "):
            doc.add_heading(line[5:].strip(), level=3)
            last_content_line = line[5:].strip()
            continue
        if line.lstrip().startswith(("- ", "* ")):
            doc.add_paragraph(line.lstrip()[2:].strip(), style="List Bullet")
            last_content_line = line.lstrip()[2:].strip()
            continue
        if re.match(r"^\d+\.\s+", line.strip()):
            doc.add_paragraph(re.sub(r"^\d+\.\s+", "", line.strip()), style="List Number")
            last_content_line = re.sub(r"^\d+\.\s+", "", line.strip())
            continue
        doc.add_paragraph(line.strip())
        last_content_line = line.strip()

    flush_table()
    if code_lines:
        add_prompt_box(doc, "\n".join(code_lines))

def json_to_markdown(data: dict) -> str:
    if "markdown" in data:
        return str(data["markdown"])
    title = data.get("title", "AI 视频提示词生产模板")
    sections = data.get("sections", [])
    chunks = [f"# {title}", "## 快速导航菜单"]
    for section in sections:
        chunks.append(f"## {section.get('title', '未命名章节')}")
        body = section.get("body", "")
        if isinstance(body, list):
            chunks.extend(str(item) for item in body)
        else:
            chunks.append(str(body))
    return "\n\n".join(chunks)


def read_input(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json_to_markdown(json.loads(text))
    return text


def validate_forbidden_terms(text: str) -> list[str]:
    return [term for term in FORBIDDEN_TERMS if term in text]


def export_pdf(docx_path: Path) -> Path | None:
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return None
    subprocess.run(
        [soffice, "--headless", "--convert-to", "pdf", "--outdir", str(docx_path.parent), str(docx_path)],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    pdf_path = docx_path.with_suffix(".pdf")
    return pdf_path if pdf_path.exists() else None


def build_doc(markdown: str, project: str, outdir: Path) -> Path:
    forbidden = validate_forbidden_terms(markdown)
    if forbidden:
        terms = "、".join(forbidden)
        raise SystemExit(f"Input content contains forbidden final-document terms: {terms}")

    doc = Document()
    set_default_styles(doc)
    configure_page(doc)
    sections = find_sections(markdown)

    title = doc.add_paragraph("AI 视频提示词生产模板", style="Title")
    title.alignment = 0
    add_navigation(doc, sections)
    add_markdown(doc, markdown)

    outdir.mkdir(parents=True, exist_ok=True)
    filename = f"{slugify_filename(project)}_AI视频提示词生产包.docx"
    output = outdir / filename
    doc.save(output)
    return output


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate an AI video prompt Word document.")
    parser.add_argument("--input", required=True, help="Path to generated Markdown or JSON content.")
    parser.add_argument("--project", required=True, help="Project name or script content summary for the filename.")
    parser.add_argument("--outdir", default=".", help="Output directory.")
    parser.add_argument("--bundle-dir", help="Create/use a script-named folder for final deliverables.")
    parser.add_argument("--keep-source", action="store_true", help="Copy the source Markdown/JSON into source_markdown/.")
    parser.add_argument("--pdf", action="store_true", help="Also export PDF beside the Word file when LibreOffice is available.")
    args = parser.parse_args(argv)

    input_path = Path(args.input)
    markdown = read_input(input_path)
    deliverables_dir, source_dir = resolve_output_dirs(Path(args.outdir), args.bundle_dir)
    output = build_doc(markdown, args.project, deliverables_dir)
    print(output)

    if args.keep_source:
        source_dir.mkdir(parents=True, exist_ok=True)
        source_name = f"{slugify_filename(args.project)}{input_path.suffix.lower() or '.md'}"
        shutil.copy2(input_path, source_dir / source_name)

    if args.pdf:
        pdf = export_pdf(output)
        if not pdf:
            raise SystemExit("PDF export requires LibreOffice/soffice to avoid broken Chinese layout.")
        print(pdf)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

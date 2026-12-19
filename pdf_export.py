"""Generate downloadable multilingual PDF and text packs for books, chapters, syllabi, and papers."""

import io
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

WINDOWS_FONTS = [
    "C:/Windows/Fonts/Nirmala.ttc",
    "C:/Windows/Fonts/Nirmala.ttf",
    "C:/Windows/Fonts/arial.ttf",
]


def _load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in WINDOWS_FONTS:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                continue
    return ImageFont.load_default()


def _render_pdf_document(
    header_tag: str,
    title: str,
    meta_lines: list[str],
    sections: list[tuple[str, str]],
) -> bytes:
    """Render structured multi-section educational content into a multi-page Unicode PDF."""
    page_w, page_h = 1240, 1754
    margin_x = 85
    max_text_w = page_w - 2 * margin_x

    title_font = _load_font(36)
    meta_font = _load_font(22)
    body_font = _load_font(23)
    small_font = _load_font(18)

    pages: list[Image.Image] = []

    def new_page() -> tuple[Image.Image, ImageDraw.ImageDraw, int]:
        img = Image.new("RGB", (page_w, page_h), "#ffffff")
        draw = ImageDraw.Draw(img)
        draw.rectangle([0, 0, page_w, 22], fill="#154c79")
        pages.append(img)
        return img, draw, 70

    def wrap_text(draw: ImageDraw.ImageDraw, text: str, font) -> list[str]:
        lines: list[str] = []
        for raw_para in (text or "").splitlines():
            if not raw_para.strip():
                lines.append("")
                continue
            words = raw_para.split(" ")
            current = ""
            for word in words:
                candidate = f"{current} {word}".strip()
                bbox = draw.textbbox((0, 0), candidate, font=font)
                if bbox[2] - bbox[0] <= max_text_w:
                    current = candidate
                else:
                    if current:
                        lines.append(current)
                    current = word
            if current:
                lines.append(current)
        return lines

    def stamp_footer(draw: ImageDraw.ImageDraw, page_num: int) -> None:
        draw.text(
            (margin_x, page_h - 60),
            f"Page {page_num}  •  Government School Multilingual Digital Library (Classes 6–12)",
            font=small_font,
            fill="#64748b",
        )

    _, draw, y = new_page()

    draw.rectangle([margin_x, y, page_w - margin_x, y + 48], fill="#e8f2fc")
    draw.text((margin_x + 16, y + 12), header_tag[:95], font=small_font, fill="#154c79")
    y += 72

    for line in wrap_text(draw, title, title_font):
        draw.text((margin_x, y), line, font=title_font, fill="#10253b")
        y += 46
    y += 8

    for ml in meta_lines:
        for wml in wrap_text(draw, ml, meta_font):
            draw.text((margin_x, y), wml, font=meta_font, fill="#3b4d61")
            y += 30

    y += 10
    draw.line([(margin_x, y), (page_w - margin_x, y)], fill="#cbd5e1", width=2)
    y += 26

    for heading, body in sections:
        if y > page_h - 160:
            stamp_footer(draw, len(pages))
            _, draw, y = new_page()
        draw.text((margin_x, y), heading, font=meta_font, fill="#154c79")
        y += 36
        for line in wrap_text(draw, body, body_font):
            if y > page_h - 110:
                stamp_footer(draw, len(pages))
                _, draw, y = new_page()
            if line == "":
                y += 16
            else:
                draw.text((margin_x, y), line, font=body_font, fill="#1f2937")
                y += 33
        y += 18

    stamp_footer(draw, len(pages))
    buf = io.BytesIO()
    pages[0].save(buf, format="PDF", resolution=150.0, save_all=True, append_images=pages[1:])
    return buf.getvalue()


def generate_book_pdf(book: dict) -> bytes:
    return _render_pdf_document(
        header_tag=f"GOVERNMENT SYLLABUS DIGITAL LIBRARY  |  {book['board']}  |  {book['grade']}",
        title=book["title"],
        meta_lines=[
            f"Author / Publisher: {book['author']}",
            f"Language: {book['language']}   |   State: {book['state_name']}   |   Subject: {book['subject']}",
            f"Source: {book['source_dataset']}",
        ],
        sections=[
            ("Overview", book["description"]),
            ("Syllabus Chapter & Study Content", book["content_text"]),
        ],
    )


def generate_chapter_pdf(chapter: dict, unit: dict) -> bytes:
    return _render_pdf_document(
        header_tag=f"{unit['board']}  |  {unit['grade']}  |  {unit['subject']}",
        title=f"Chapter {chapter['chapter_number']}: {chapter['chapter_title']}",
        meta_lines=[
            f"Unit: {unit['unit_title']}   |   State Scope: {unit['state_scope']}",
            f"Language: {chapter['language']}   |   Source: {chapter['source_dataset']}",
            f"Official Textbook Portal: {chapter['official_chapter_pdf_url']}",
        ],
        sections=[
            ("Learning Objectives", chapter["learning_objectives"]),
            ("Key Concepts & Study Notes", chapter["study_notes"]),
            ("Teacher Thoughts, New Relations & Advice", chapter["teacher_relation_notes"]),
            ("Practice Questions", chapter["practice_questions"]),
        ],
    )


def generate_subject_syllabus_pdf(state_name: str, board: str, grade: str, subject: str, units_with_chapters: list[dict]) -> bytes:
    sections: list[tuple[str, str]] = []
    for u in units_with_chapters:
        ch_lines = "\n".join(
            f"  Ch {c['chapter_number']}. {c['chapter_title']}\n     Key Concept: {c['key_concepts'][:110]}"
            for c in u["chapters"]
        )
        body = (
            f"Textbook / Module: {u['book_title']} ({u['language']})\n"
            f"Teacher Guidance: {u['teacher_thoughts']}\n"
            f"Exam Strategy: {u['exam_advice']}\n\n"
            f"Chapters:\n{ch_lines}"
        )
        sections.append((f"Unit {u['unit_number']}: {u['unit_title']}", body))

    return _render_pdf_document(
        header_tag=f"COMPLETE SUBJECT SYLLABUS  |  {state_name}  |  {grade}  |  {subject}",
        title=f"{grade} {subject} — Complete Government Syllabus",
        meta_lines=[
            f"State: {state_name}   |   Board: {board}",
            f"Total Units: {len(units_with_chapters)}   |   Official NCERT Portal: https://ncert.nic.in/textbook.php",
        ],
        sections=sections or [("Syllabus", "No units matched.")],
    )


def generate_paper_pdf(paper: dict) -> bytes:
    return _render_pdf_document(
        header_tag=f"{paper['paper_type'].upper()}  |  {paper['board']}  |  {paper['grade']}",
        title=paper["title"],
        meta_lines=[
            f"State: {paper['state_name']}   |   Subject: {paper['subject']}   |   Year: {paper['exam_year']}",
            f"Language: {paper['language']}   |   Source: {paper['source']}",
        ],
        sections=[
            ("Question Paper", paper["questions_text"]),
            ("Marking Scheme & Teacher Advice", paper["marking_scheme"]),
        ],
    )


def generate_book_text(book: dict) -> str:
    """Create a clean UTF-8 plain-text study pack for lightweight offline devices."""
    divider = "=" * 72
    return (
        f"{divider}\n"
        f"{book['title']}\n"
        f"{divider}\n"
        f"Board      : {book['board']}\n"
        f"State      : {book['state_name']}\n"
        f"Grade      : {book['grade']}\n"
        f"Subject    : {book['subject']}\n"
        f"Language   : {book['language']}\n"
        f"Author     : {book['author']}\n"
        f"Keywords   : {book['keywords']}\n"
        f"Source     : {book['source_dataset']}\n"
        f"{divider}\n\n"
        f"OVERVIEW:\n{textwrap.fill(book['description'], 80)}\n\n"
        f"SYLLABUS CONTENT:\n{book['content_text']}\n"
    )

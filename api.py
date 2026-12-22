"""RESTful JSON API Blueprint for the Multilingual Government School Digital Library."""

import json
import re
from pathlib import Path
from urllib.parse import unquote

from flask import Blueprint, Response, jsonify, redirect, request, send_file, session

from database import BASE_DIR, UPLOAD_DIR, get_db
from i18n import (
    ALLOWED_STATES,
    CLASS_SUBJECTS,
    GOVT_BOARDS,
    GRADES,
    LANGUAGE_BY_NAME,
    SUBJECTS,
)
from translator import convert_subject_to_language

api_bp = Blueprint("api", __name__, url_prefix="/api")


def _safe_slug(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", text).strip("_")[:60] or "resource"


def _require_role(*roles: str):
    if not session.get("user_id"):
        return jsonify({"error": "Authentication required"}), 401
    if roles and session.get("role") not in roles:
        return jsonify({"error": f"Forbidden: requires role in {', '.join(roles)}"}), 403
    return None


def _resolve_local_pdf_response(url_or_path: str, download_filename: str):
    """Serve a real local PDF file from static/dataset_pdfs or uploads, or redirect to external URL."""
    val = (url_or_path or "").strip()
    if val.startswith("/static/"):
        rel_path = unquote(val.lstrip("/"))
        file_path = (BASE_DIR / rel_path).resolve()
        if file_path.is_file() and str(file_path).startswith(str((BASE_DIR / "static").resolve())):
            return send_file(file_path, mimetype="application/pdf", as_attachment=True, download_name=download_filename)
    elif val.startswith("/uploads/"):
        fname = Path(unquote(val)).name
        file_path = (UPLOAD_DIR / fname).resolve()
        if file_path.is_file():
            return send_file(file_path, mimetype="application/pdf", as_attachment=True, download_name=download_filename)
    elif val.startswith(("http://", "https://")):
        return redirect(val)
    return None


@api_bp.get("/health")
def health():
    with get_db() as con:
        counts = {
            "languages": con.execute("SELECT COUNT(*) FROM languages").fetchone()[0],
            "states": con.execute("SELECT COUNT(*) FROM states_education").fetchone()[0],
            "books": con.execute("SELECT COUNT(*) FROM books").fetchone()[0],
            "videos": con.execute("SELECT COUNT(*) FROM videos").fetchone()[0],
            "quizzes": con.execute("SELECT COUNT(*) FROM quizzes").fetchone()[0],
            "syllabus_units": con.execute("SELECT COUNT(*) FROM syllabus_units").fetchone()[0],
            "syllabus_chapters": con.execute("SELECT COUNT(*) FROM syllabus_chapters").fetchone()[0],
            "previous_papers": con.execute("SELECT COUNT(*) FROM previous_papers").fetchone()[0],
        }
    return jsonify({"status": "ok", "govt_syllabus_only": True, "grades": GRADES, "counts": counts})


@api_bp.get("/languages")
def list_languages():
    with get_db() as con:
        rows = [dict(r) for r in con.execute("SELECT * FROM languages ORDER BY name").fetchall()]
    return jsonify({"count": len(rows), "languages": rows})


@api_bp.get("/states")
def list_states():
    q = (request.args.get("q") or "").strip().lower()
    with get_db() as con:
        rows = con.execute("SELECT * FROM states_education ORDER BY state_name").fetchall()
    result = []
    for r in rows:
        item = dict(r)
        item["supported_languages"] = json.loads(item["supported_languages"])
        if q and q not in item["state_name"].lower() and q not in item["board_name"].lower() and q not in item["primary_language"].lower():
            continue
        result.append(item)
    return jsonify({"count": len(result), "states": result})


@api_bp.get("/states/<path:state_name>")
def state_detail(state_name: str):
    with get_db() as con:
        state = con.execute(
            "SELECT * FROM states_education WHERE lower(state_name) = lower(?)",
            (state_name.strip(),),
        ).fetchone()
        if not state:
            return jsonify({"error": "State not found"}), 404
        state_dict = dict(state)
        state_dict["supported_languages"] = json.loads(state_dict["supported_languages"])

        books = [
            dict(b)
            for b in con.execute(
                "SELECT id, title, author, language, grade, subject, board, resource_type, full_pdf_url FROM books WHERE state_name = ? OR language = ? ORDER BY grade, title",
                (state_dict["state_name"], state_dict["primary_language"]),
            ).fetchall()
        ]
        videos = [
            dict(v)
            for v in con.execute(
                "SELECT id, title, instructor, language, grade, subject, board, duration_minutes FROM videos WHERE state_name = ? OR language = ? ORDER BY grade, title",
                (state_dict["state_name"], state_dict["primary_language"]),
            ).fetchall()
        ]
        quizzes = [
            dict(qz)
            for qz in con.execute(
                "SELECT id, title, language, grade, subject, board FROM quizzes WHERE state_name = ? OR language = ? ORDER BY grade, title",
                (state_dict["state_name"], state_dict["primary_language"]),
            ).fetchall()
        ]
    return jsonify({"state": state_dict, "books": books, "videos": videos, "quizzes": quizzes})


@api_bp.get("/syllabus")
def syllabus_metadata():
    with get_db() as con:
        langs = [dict(r) for r in con.execute("SELECT code, name, native_name FROM languages ORDER BY name").fetchall()]
        states = [r["state_name"] for r in con.execute("SELECT state_name FROM states_education ORDER BY state_name").fetchall()]
    return jsonify({
        "govt_syllabus_only": True,
        "languages": langs,
        "states": states or ALLOWED_STATES,
        "boards": GOVT_BOARDS,
        "grades": GRADES,
        "subjects": SUBJECTS,
        "class_subjects": CLASS_SUBJECTS,
    })


@api_bp.get("/books")
def list_books():
    q = (request.args.get("q") or "").strip().lower()
    language = (request.args.get("language") or "All").strip()
    state = (request.args.get("state") or "All").strip()
    grade = (request.args.get("grade") or "All").strip()
    subject = (request.args.get("subject") or "All").strip()
    resource_type = (request.args.get("type") or "All").strip()

    sql = (
        "SELECT id, title, author, language, language_code, state_name, board, grade, subject, "
        "resource_type, keywords, description, file_path, full_pdf_url, uploaded_by, source_dataset, "
        "downloads_count, views_count, created_at FROM books WHERE is_govt_syllabus = 1"
    )
    params: list = []

    if language != "All":
        sql += " AND language = ?"
        params.append(language)
    if state != "All":
        sql += " AND state_name = ?"
        params.append(state)
    if grade != "All":
        sql += " AND grade = ?"
        params.append(grade)
    if subject != "All":
        sql += " AND subject = ?"
        params.append(subject)
    if resource_type != "All":
        sql += " AND resource_type = ?"
        params.append(resource_type)
    if q:
        sql += " AND (lower(title) LIKE ? OR lower(author) LIKE ? OR lower(keywords) LIKE ? OR lower(description) LIKE ? OR lower(board) LIKE ?)"
        like_q = f"%{q}%"
        params.extend([like_q, like_q, like_q, like_q, like_q])

    sql += " ORDER BY id DESC"
    with get_db() as con:
        rows = [dict(r) for r in con.execute(sql, params).fetchall()]
    return jsonify({"count": len(rows), "books": rows})


@api_bp.get("/books/<int:book_id>")
def get_book(book_id: int):
    with get_db() as con:
        book = con.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        if not book:
            return jsonify({"error": "Book not found"}), 404
        con.execute("UPDATE books SET views_count = views_count + 1 WHERE id = ?", (book_id,))
    return jsonify({"book": dict(book)})


@api_bp.post("/books")
def create_book():
    auth_err = _require_role("teacher", "admin")
    if auth_err:
        return auth_err
    data = request.get_json(silent=True) or {}
    required = ("title", "author", "language", "state_name", "board", "grade", "subject", "description", "content_text")
    missing = [k for k in required if not str(data.get(k, "")).strip()]
    if missing:
        return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400

    lang_meta = LANGUAGE_BY_NAME.get(data["language"])
    if not lang_meta:
        return jsonify({"error": "Unsupported language. Must be one of: English, Kannada, Hindi, Telugu, Tamil."}), 400

    grade = str(data["grade"]).strip()
    if grade not in GRADES:
        return jsonify({"error": "Grade must be between Class 6 and Class 10."}), 400

    board = str(data["board"]).strip()
    if not any(tag in board.upper() for tag in ("NCERT", "SCERT", "DSERT", "CBSE", "STATE")):
        return jsonify({"error": "Only Government School Syllabus boards (NCERT/SCERT/DSERT) are permitted."}), 400

    with get_db() as con:
        cur = con.execute(
            """
            INSERT INTO books (
                title, author, language, language_code, state_name, board, grade,
                subject, resource_type, keywords, description, content_text,
                full_pdf_url, uploaded_by, is_govt_syllabus, source_dataset
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
            """,
            (
                data["title"].strip(),
                data["author"].strip(),
                lang_meta["name"],
                lang_meta["code"],
                data["state_name"].strip(),
                board,
                grade,
                data["subject"].strip(),
                data.get("resource_type", "Teacher Notes").strip(),
                data.get("keywords", "").strip(),
                data["description"].strip(),
                data["content_text"].strip(),
                data.get("full_pdf_url", "").strip(),
                session.get("user_name", "Teacher Upload"),
                data.get("source_dataset", "Teacher Government Syllabus Upload"),
            ),
        )
        book_id = cur.lastrowid
        created = dict(con.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone())
    return jsonify({"message": "Book created", "book": created}), 201


@api_bp.put("/books/<int:book_id>")
def update_book(book_id: int):
    auth_err = _require_role("teacher", "admin")
    if auth_err:
        return auth_err
    data = request.get_json(silent=True) or {}
    with get_db() as con:
        existing = con.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        if not existing:
            return jsonify({"error": "Book not found"}), 404
        lang_name = data.get("language", existing["language"])
        lang_meta = LANGUAGE_BY_NAME.get(lang_name)
        if not lang_meta:
            return jsonify({"error": "Unsupported language"}), 400

        con.execute(
            """
            UPDATE books SET
                title = ?, author = ?, language = ?, language_code = ?, state_name = ?,
                board = ?, grade = ?, subject = ?, resource_type = ?, keywords = ?,
                description = ?, content_text = ?
            WHERE id = ?
            """,
            (
                data.get("title", existing["title"]).strip(),
                data.get("author", existing["author"]).strip(),
                lang_meta["name"],
                lang_meta["code"],
                data.get("state_name", existing["state_name"]).strip(),
                data.get("board", existing["board"]).strip(),
                data.get("grade", existing["grade"]).strip(),
                data.get("subject", existing["subject"]).strip(),
                data.get("resource_type", existing["resource_type"]).strip(),
                data.get("keywords", existing["keywords"]).strip(),
                data.get("description", existing["description"]).strip(),
                data.get("content_text", existing["content_text"]).strip(),
                book_id,
            ),
        )
        updated = dict(con.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone())
    return jsonify({"message": "Book updated", "book": updated})


@api_bp.delete("/books/<int:book_id>")
def delete_book(book_id: int):
    auth_err = _require_role("admin", "teacher")
    if auth_err:
        return auth_err
    with get_db() as con:
        cur = con.execute("DELETE FROM books WHERE id = ?", (book_id,))
        if cur.rowcount == 0:
            return jsonify({"error": "Book not found"}), 404
    return jsonify({"message": "Book deleted", "id": book_id})


@api_bp.get("/books/<int:book_id>/download")
def download_book(book_id: int):
    fmt = (request.args.get("format") or "pdf").lower()
    with get_db() as con:
        row = con.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        if not row:
            return jsonify({"error": "Book not found"}), 404
        con.execute("UPDATE books SET downloads_count = downloads_count + 1 WHERE id = ?", (book_id,))
        book = dict(row)

    filename_base = _safe_slug(f"{book['language_code']}_{book['grade']}_{book['subject']}")
    if fmt == "txt":
        txt = f"{book['title']}\n{book['board']} | {book['grade']} | {book['subject']}\n\n{book['content_text']}\n"
        return Response(
            txt.encode("utf-8"),
            mimetype="text/plain; charset=utf-8",
            headers={"Content-Disposition": f'attachment; filename="{filename_base}.txt"'},
        )

    # Serve real dataset PDF or uploaded PDF only (no AI-generated synthetic PDFs)
    if book.get("file_path"):
        uploaded_path = (UPLOAD_DIR / Path(book["file_path"]).name).resolve()
        if uploaded_path.is_file() and uploaded_path.suffix.lower() == ".pdf":
            return send_file(uploaded_path, mimetype="application/pdf", as_attachment=True, download_name=f"{filename_base}.pdf")
    resp = _resolve_local_pdf_response(book.get("full_pdf_url", ""), f"{filename_base}.pdf")
    if resp is not None:
        return resp
    return jsonify({"error": "No official PDF file is attached to this resource."}), 404


@api_bp.get("/videos")
def list_videos():
    q = (request.args.get("q") or "").strip().lower()
    language = (request.args.get("language") or "All").strip()
    state = (request.args.get("state") or "All").strip()
    grade = (request.args.get("grade") or "All").strip()
    subject = (request.args.get("subject") or "All").strip()

    sql = "SELECT * FROM videos WHERE 1=1"
    params: list = []
    if language != "All":
        sql += " AND language = ?"
        params.append(language)
    if state != "All":
        sql += " AND state_name = ?"
        params.append(state)
    if grade != "All":
        sql += " AND grade = ?"
        params.append(grade)
    if subject != "All":
        sql += " AND subject = ?"
        params.append(subject)
    if q:
        sql += " AND (lower(title) LIKE ? OR lower(description) LIKE ? OR lower(keywords) LIKE ?)"
        like_q = f"%{q}%"
        params.extend([like_q, like_q, like_q])
    sql += " ORDER BY id DESC"

    with get_db() as con:
        rows = []
        for r in con.execute(sql, params).fetchall():
            item = dict(r)
            item["lesson_slides"] = json.loads(item["lesson_slides_json"])
            rows.append(item)
    return jsonify({"count": len(rows), "videos": rows})


@api_bp.post("/videos")
def create_video():
    auth_err = _require_role("teacher", "admin")
    if auth_err:
        return auth_err
    data = request.get_json(silent=True) or {}
    required = ("title", "instructor", "language", "state_name", "board", "grade", "subject", "description")
    missing = [k for k in required if not str(data.get(k, "")).strip()]
    if missing:
        return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400
    lang_meta = LANGUAGE_BY_NAME.get(data["language"])
    if not lang_meta:
        return jsonify({"error": "Unsupported language"}), 400

    slides = data.get("lesson_slides") or [
        {"heading": data["title"], "bullets": [data["description"]], "formula_or_key": data.get("keywords", "")}
    ]
    with get_db() as con:
        cur = con.execute(
            """
            INSERT INTO videos (
                title, instructor, language, language_code, state_name, board,
                grade, subject, duration_minutes, keywords, description, lesson_slides_json, uploaded_by
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["title"].strip(),
                data["instructor"].strip(),
                lang_meta["name"],
                lang_meta["code"],
                data["state_name"].strip(),
                data["board"].strip(),
                data["grade"].strip(),
                data["subject"].strip(),
                int(data.get("duration_minutes", 10)),
                data.get("keywords", "").strip(),
                data["description"].strip(),
                json.dumps(slides, ensure_ascii=False),
                session.get("user_name", "Teacher Upload"),
            ),
        )
        created = dict(con.execute("SELECT * FROM videos WHERE id = ?", (cur.lastrowid,)).fetchone())
    return jsonify({"message": "Video lesson created", "video": created}), 201


@api_bp.get("/quizzes")
def list_quizzes():
    language = (request.args.get("language") or "All").strip()
    state = (request.args.get("state") or "All").strip()
    grade = (request.args.get("grade") or "All").strip()
    subject = (request.args.get("subject") or "All").strip()

    sql = """
        SELECT q.*, COUNT(qq.id) AS question_count
        FROM quizzes q
        LEFT JOIN quiz_questions qq ON qq.quiz_id = q.id
        WHERE 1=1
    """
    params: list = []
    if language != "All":
        sql += " AND q.language = ?"
        params.append(language)
    if state != "All":
        sql += " AND q.state_name = ?"
        params.append(state)
    if grade != "All":
        sql += " AND q.grade = ?"
        params.append(grade)
    if subject != "All":
        sql += " AND q.subject = ?"
        params.append(subject)
    sql += " GROUP BY q.id ORDER BY q.id DESC"

    with get_db() as con:
        rows = [dict(r) for r in con.execute(sql, params).fetchall()]
    return jsonify({"count": len(rows), "quizzes": rows})


@api_bp.get("/quizzes/<int:quiz_id>")
def get_quiz(quiz_id: int):
    with get_db() as con:
        quiz = con.execute("SELECT * FROM quizzes WHERE id = ?", (quiz_id,)).fetchone()
        if not quiz:
            return jsonify({"error": "Quiz not found"}), 404
        questions = [
            dict(r)
            for r in con.execute(
                "SELECT id, question_text, option_a, option_b, option_c, option_d FROM quiz_questions WHERE quiz_id = ? ORDER BY id",
                (quiz_id,),
            ).fetchall()
        ]
    return jsonify({"quiz": dict(quiz), "questions": questions})


@api_bp.post("/quizzes/<int:quiz_id>/submit")
def submit_quiz(quiz_id: int):
    data = request.get_json(silent=True) or {}
    answers = data.get("answers", {})
    with get_db() as con:
        quiz = con.execute("SELECT * FROM quizzes WHERE id = ?", (quiz_id,)).fetchone()
        if not quiz:
            return jsonify({"error": "Quiz not found"}), 404
        questions = [dict(r) for r in con.execute("SELECT * FROM quiz_questions WHERE quiz_id = ? ORDER BY id", (quiz_id,)).fetchall()]
        score = 0
        details = []
        for q in questions:
            chosen = str(answers.get(str(q["id"]), "")).strip().upper()
            is_correct = chosen == q["correct_option"].upper()
            if is_correct:
                score += 1
            details.append({
                "question_id": q["id"],
                "chosen": chosen,
                "correct_option": q["correct_option"],
                "is_correct": is_correct,
                "explanation": q["explanation"],
            })
        total = len(questions)
        pct = round((score / total) * 100, 1) if total else 0.0
        if session.get("user_id"):
            con.execute(
                "INSERT INTO quiz_attempts (user_id, quiz_id, score, total_questions, percentage, answers_json) VALUES (?, ?, ?, ?, ?, ?)",
                (session["user_id"], quiz_id, score, total, pct, json.dumps(answers)),
            )
    return jsonify({"quiz_id": quiz_id, "score": score, "total_questions": total, "percentage": pct, "details": details})


@api_bp.get("/stats")
def platform_stats():
    with get_db() as con:
        by_language = [dict(r) for r in con.execute("SELECT language, COUNT(*) AS books FROM books GROUP BY language ORDER BY books DESC").fetchall()]
        by_grade = [dict(r) for r in con.execute("SELECT grade, COUNT(*) AS units FROM syllabus_units GROUP BY grade ORDER BY grade").fetchall()]
        infra_totals = dict(
            con.execute(
                """
                SELECT COUNT(*) AS states_covered,
                       SUM(govt_schools_total) AS total_govt_schools,
                       ROUND(AVG(govt_library_pct), 2) AS avg_govt_library_pct,
                       ROUND(AVG(govt_computer_pct), 2) AS avg_govt_computer_pct,
                       ROUND(AVG(govt_internet_pct), 2) AS avg_govt_internet_pct,
                       SUM(total_enrollment) AS total_enrollment,
                       SUM(total_teachers) AS total_teachers
                FROM states_education
                """
            ).fetchone()
        )
    return jsonify({"infrastructure": infra_totals, "by_language": by_language, "by_grade": by_grade})


@api_bp.get("/syllabus/units")
def api_syllabus_units():
    state = (request.args.get("state") or "").strip()
    grade = (request.args.get("grade") or "").strip()
    subject = (request.args.get("subject") or "").strip()

    sql = "SELECT * FROM syllabus_units WHERE 1=1"
    params: list = []
    if state:
        sql += " AND (state_scope = ? OR state_scope LIKE 'All States%')"
        params.append(state)
    if grade:
        sql += " AND grade = ?"
        params.append(grade)
    if subject:
        sql += " AND subject = ?"
        params.append(subject)
    sql += " ORDER BY grade, subject, unit_number, id"

    with get_db() as con:
        units = []
        for u in con.execute(sql, params).fetchall():
            item = dict(u)
            item["chapters"] = [
                dict(c)
                for c in con.execute(
                    "SELECT id, chapter_number, chapter_title, language, official_chapter_pdf_url FROM syllabus_chapters WHERE unit_id = ? ORDER BY chapter_number, id",
                    (item["id"],),
                ).fetchall()
            ]
            units.append(item)
    return jsonify({"count": len(units), "units": units})


@api_bp.get("/syllabus/chapters/<int:chapter_id>")
def api_chapter_detail(chapter_id: int):
    with get_db() as con:
        ch = con.execute("SELECT * FROM syllabus_chapters WHERE id = ?", (chapter_id,)).fetchone()
        if not ch:
            return jsonify({"error": "Chapter not found"}), 404
        unit = con.execute("SELECT * FROM syllabus_units WHERE id = ?", (ch["unit_id"],)).fetchone()
    return jsonify({"unit": dict(unit), "chapter": dict(ch)})


@api_bp.get("/chapters/<int:chapter_id>/download")
def download_chapter_pdf(chapter_id: int):
    with get_db() as con:
        ch = con.execute("SELECT * FROM syllabus_chapters WHERE id = ?", (chapter_id,)).fetchone()
        if not ch:
            return jsonify({"error": "Chapter not found"}), 404
        unit = con.execute("SELECT * FROM syllabus_units WHERE id = ?", (ch["unit_id"],)).fetchone()
    ch_dict = dict(ch)
    unit_dict = dict(unit)
    fname = _safe_slug(f"{unit_dict['grade']}_{unit_dict['subject']}_ch{ch_dict['chapter_number']}") + ".pdf"

    resp = _resolve_local_pdf_response(ch_dict.get("official_chapter_pdf_url", ""), fname)
    if resp is not None:
        return resp
    resp2 = _resolve_local_pdf_response(unit_dict.get("full_pdf_url", ""), fname)
    if resp2 is not None:
        return resp2
    return jsonify({"error": "No official dataset PDF file is available for this chapter."}), 404


@api_bp.get("/syllabus/download")
def download_subject_syllabus_pdf():
    state = (request.args.get("state") or "Karnataka").strip()
    grade = (request.args.get("grade") or "Class 10").strip()
    subject = (request.args.get("subject") or "English").strip()
    with get_db() as con:
        unit = con.execute(
            """
            SELECT * FROM syllabus_units
            WHERE grade = ? AND (subject = ? OR language = ?)
              AND (state_scope = ? OR state_scope LIKE 'All States%')
            ORDER BY CASE WHEN full_pdf_url != '' THEN 0 ELSE 1 END, id
            LIMIT 1
            """,
            (grade, subject, subject, state),
        ).fetchone()
    if not unit:
        return jsonify({"error": "No official dataset PDF found for that Class and Subject."}), 404
    unit_dict = dict(unit)
    fname = _safe_slug(f"{state}_{grade}_{subject}_syllabus") + ".pdf"
    resp = _resolve_local_pdf_response(unit_dict.get("full_pdf_url") or unit_dict.get("official_pdf_url", ""), fname)
    if resp is not None:
        return resp
    return jsonify({"error": "No local PDF attached for this subject."}), 404


@api_bp.get("/papers")
def api_papers():
    state = (request.args.get("state") or "All").strip()
    grade = (request.args.get("grade") or "All").strip()
    subject = (request.args.get("subject") or "All").strip()
    sql = "SELECT * FROM previous_papers WHERE 1=1"
    params: list = []
    if state != "All":
        sql += " AND state_name = ?"
        params.append(state)
    if grade != "All":
        sql += " AND grade = ?"
        params.append(grade)
    if subject != "All":
        sql += " AND subject = ?"
        params.append(subject)
    sql += " ORDER BY exam_year DESC, id DESC"
    with get_db() as con:
        rows = [dict(r) for r in con.execute(sql, params).fetchall()]
    return jsonify({"count": len(rows), "papers": rows})


@api_bp.get("/papers/<int:paper_id>/download")
def download_paper_pdf(paper_id: int):
    with get_db() as con:
        paper = con.execute("SELECT * FROM previous_papers WHERE id = ?", (paper_id,)).fetchone()
    if not paper:
        return jsonify({"error": "Previous question paper not found"}), 404
    p = dict(paper)
    resp = _resolve_local_pdf_response(p.get("official_url", ""), _safe_slug(f"{p['state_name']}_{p['grade']}_{p['subject']}_{p['exam_year']}") + ".pdf")
    if resp is not None:
        return resp
    return jsonify({"error": "Official paper PDF is only available via external board link."}), 404


@api_bp.post("/translate")
def api_translate():
    data = request.get_json(silent=True) or {}
    target_language = (data.get("target_language") or "Kannada").strip()
    subject = (data.get("subject") or "Social Science").strip()
    grade = (data.get("grade") or "Class 10").strip()
    if target_language not in LANGUAGE_BY_NAME:
        return jsonify({"error": "Supported languages: English, Kannada, Hindi, Telugu, Tamil."}), 400
    result = convert_subject_to_language(target_language=target_language, subject=subject, grade=grade)
    return jsonify(result)


@api_bp.get("/notifications")
def api_notifications():
    with get_db() as con:
        rows = [dict(r) for r in con.execute("SELECT * FROM notifications ORDER BY id DESC LIMIT 15").fetchall()]
    return jsonify({"count": len(rows), "notifications": rows})

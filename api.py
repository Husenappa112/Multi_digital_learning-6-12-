"""RESTful JSON API Blueprint for the Multilingual Government School Digital Library."""

import json
import os
import re
from flask import Blueprint, Response, jsonify, request, session

from chatbot import ask_syllabus_tutor, translate_educational_text
from database import get_db
from i18n import CLASS_SUBJECTS, GOVT_BOARDS, GRADES, LANGUAGE_BY_NAME, SUBJECTS
from pdf_export import (
    generate_book_pdf,
    generate_book_text,
    generate_chapter_pdf,
    generate_paper_pdf,
    generate_subject_syllabus_pdf,
)

api_bp = Blueprint("api", __name__, url_prefix="/api")


def _require_role(*roles: str):
    role = session.get("role")
    if not session.get("user_id") or role not in roles:
        return jsonify({"error": "Authentication with teacher/admin role required."}), 403
    return None


def _safe_slug(text: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_-]+", "_", text).strip("_")
    return cleaned[:60] or "govt_syllabus_ebook"


@api_bp.get("/health")
def health():
    with get_db() as con:
        counts = {
            "languages": con.execute("SELECT COUNT(*) FROM languages").fetchone()[0],
            "states": con.execute("SELECT COUNT(*) FROM states_education").fetchone()[0],
            "books": con.execute("SELECT COUNT(*) FROM books").fetchone()[0],
            "videos": con.execute("SELECT COUNT(*) FROM videos").fetchone()[0],
            "quizzes": con.execute("SELECT COUNT(*) FROM quizzes").fetchone()[0],
            "kaggle_qa": con.execute("SELECT COUNT(*) FROM kaggle_curriculum_qa").fetchone()[0],
            "syllabus_units": con.execute("SELECT COUNT(*) FROM syllabus_units").fetchone()[0],
            "syllabus_chapters": con.execute("SELECT COUNT(*) FROM syllabus_chapters").fetchone()[0],
            "previous_papers": con.execute("SELECT COUNT(*) FROM previous_papers").fetchone()[0],
        }
    return jsonify({"status": "ok", "govt_syllabus_only": True, "counts": counts})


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
                "SELECT id, title, author, language, grade, subject, board, resource_type FROM books WHERE state_name = ? OR language = ? ORDER BY grade, title",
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
        "states": states,
        "boards": GOVT_BOARDS,
        "grades": GRADES,
        "subjects": SUBJECTS,
    })


@api_bp.get("/books")
def list_books():
    q = (request.args.get("q") or "").strip().lower()
    language = (request.args.get("language") or "All").strip()
    state = (request.args.get("state") or "All").strip()
    grade = (request.args.get("grade") or "All").strip()
    subject = (request.args.get("subject") or "All").strip()
    resource_type = (request.args.get("type") or "All").strip()

    sql = "SELECT id, title, author, language, language_code, state_name, board, grade, subject, resource_type, keywords, description, file_path, uploaded_by, source_dataset, downloads_count, views_count, created_at FROM books WHERE is_govt_syllabus = 1"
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
        return jsonify({"error": "Unsupported language. Must be one of the 12 supported Indian languages."}), 400

    board = str(data["board"]).strip()
    if not any(tag in board.upper() for tag in ("NCERT", "SCERT", "DSERT", "CBSE", "STATE", "WBBSE", "PSEB", "GCERT", "OSEPA", "JKBOSE", "UPMSP", "RBSE", "BSEB", "MPBSE", "BALBHARATI")):
        return jsonify({"error": "Only verified Government School Syllabus boards (NCERT/SCERT/DSERT/State Board) are permitted."}), 400

    with get_db() as con:
        cur = con.execute(
            """
            INSERT INTO books (
                title, author, language, language_code, state_name, board, grade,
                subject, resource_type, keywords, description, content_text,
                uploaded_by, is_govt_syllabus, source_dataset
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
            """,
            (
                data["title"].strip(),
                data["author"].strip(),
                lang_meta["name"],
                lang_meta["code"],
                data["state_name"].strip(),
                board,
                data["grade"].strip(),
                data["subject"].strip(),
                data.get("resource_type", "Teacher Notes").strip(),
                data.get("keywords", "").strip(),
                data["description"].strip(),
                data["content_text"].strip(),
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
        txt = generate_book_text(book)
        return Response(
            txt.encode("utf-8"),
            mimetype="text/plain; charset=utf-8",
            headers={"Content-Disposition": f'attachment; filename="{filename_base}.txt"'},
        )
    pdf_bytes = generate_book_pdf(book)
    return Response(
        pdf_bytes,
        mimetype="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{filename_base}.pdf"'},
    )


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
    for k in ("title", "instructor", "language", "state_name", "board", "grade", "subject", "description"):
        if not str(data.get(k, "")).strip():
            return jsonify({"error": f"Missing required field: {k}"}), 400
    lang_meta = LANGUAGE_BY_NAME.get(data["language"])
    if not lang_meta:
        return jsonify({"error": "Unsupported language"}), 400

    slides = data.get("lesson_slides") or [
        {
            "heading": data["title"].strip(),
            "bullets": [data["description"].strip()],
            "formula": f"{data['board']} • {data['grade']}",
            "narration": data["description"].strip(),
        }
    ]
    with get_db() as con:
        cur = con.execute(
            """
            INSERT INTO videos (
                title, instructor, language, language_code, state_name, board,
                grade, subject, duration_minutes, keywords, description, video_url,
                lesson_slides_json, uploaded_by
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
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
                data.get("video_url", "").strip(),
                json.dumps(slides, ensure_ascii=False),
                session.get("user_name", "Teacher Upload"),
            ),
        )
        vid = dict(con.execute("SELECT * FROM videos WHERE id = ?", (cur.lastrowid,)).fetchone())
    return jsonify({"message": "Video lesson added", "video": vid}), 201


@api_bp.delete("/videos/<int:video_id>")
def delete_video(video_id: int):
    auth_err = _require_role("admin", "teacher")
    if auth_err:
        return auth_err
    with get_db() as con:
        cur = con.execute("DELETE FROM videos WHERE id = ?", (video_id,))
        if cur.rowcount == 0:
            return jsonify({"error": "Video not found"}), 404
    return jsonify({"message": "Video deleted", "id": video_id})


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
    hide_answers = request.args.get("hide_answers") == "1"
    with get_db() as con:
        quiz = con.execute("SELECT * FROM quizzes WHERE id = ?", (quiz_id,)).fetchone()
        if not quiz:
            return jsonify({"error": "Quiz not found"}), 404
        questions = [
            dict(r)
            for r in con.execute("SELECT * FROM quiz_questions WHERE quiz_id = ? ORDER BY id", (quiz_id,)).fetchall()
        ]
        if hide_answers:
            for q in questions:
                q.pop("correct_option", None)
                q.pop("explanation", None)
    return jsonify({"quiz": dict(quiz), "questions": questions})


@api_bp.post("/quizzes/<int:quiz_id>/submit")
def submit_quiz_api(quiz_id: int):
    payload = request.get_json(silent=True) or {}
    answers = payload.get("answers", {})
    with get_db() as con:
        quiz = con.execute("SELECT * FROM quizzes WHERE id = ?", (quiz_id,)).fetchone()
        if not quiz:
            return jsonify({"error": "Quiz not found"}), 404
        questions = con.execute("SELECT * FROM quiz_questions WHERE quiz_id = ? ORDER BY id", (quiz_id,)).fetchall()
        if not questions:
            return jsonify({"error": "Quiz has no questions"}), 400

        score = 0
        details = []
        for q in questions:
            chosen = str(answers.get(str(q["id"]), "")).upper()
            is_correct = chosen == q["correct_option"].upper()
            if is_correct:
                score += 1
            details.append({
                "question_id": q["id"],
                "question_text": q["question_text"],
                "chosen": chosen,
                "correct_option": q["correct_option"],
                "is_correct": is_correct,
                "explanation": q["explanation"],
            })

        total = len(questions)
        pct = round((score / total) * 100, 1)
        if session.get("user_id"):
            con.execute(
                "INSERT INTO quiz_attempts (user_id, quiz_id, score, total_questions, percentage, answers_json) VALUES (?, ?, ?, ?, ?, ?)",
                (session["user_id"], quiz_id, score, total, pct, json.dumps(answers)),
            )
    return jsonify({"quiz_id": quiz_id, "score": score, "total": total, "percentage": pct, "details": details})


@api_bp.get("/kaggle-qa")
def search_kaggle_qa():
    q = (request.args.get("q") or "").strip().lower()
    language = (request.args.get("language") or "All").strip()
    limit = min(int(request.args.get("limit", 25)), 100)

    sql = "SELECT * FROM kaggle_curriculum_qa WHERE 1=1"
    params: list = []
    if language != "All":
        sql += " AND language = ?"
        params.append(language)
    if q:
        sql += " AND (lower(question) LIKE ? OR lower(answer) LIKE ? OR lower(subject) LIKE ?)"
        like_q = f"%{q}%"
        params.extend([like_q, like_q, like_q])
    sql += " LIMIT ?"
    params.append(limit)

    with get_db() as con:
        rows = [dict(r) for r in con.execute(sql, params).fetchall()]
    return jsonify({"count": len(rows), "records": rows})


@api_bp.get("/stats")
def platform_stats():
    with get_db() as con:
        lang_counts = [
            dict(r)
            for r in con.execute(
                "SELECT language, COUNT(*) AS book_count FROM books GROUP BY language ORDER BY book_count DESC"
            ).fetchall()
        ]
        state_summary = dict(
            con.execute(
                """
                SELECT
                    COUNT(*) AS total_states,
                    SUM(govt_schools_total) AS total_govt_schools,
                    ROUND(AVG(govt_library_pct), 2) AS avg_library_pct,
                    ROUND(AVG(govt_computer_pct), 2) AS avg_computer_pct,
                    ROUND(AVG(govt_internet_pct), 2) AS avg_internet_pct,
                    SUM(total_enrollment) AS total_students,
                    SUM(total_teachers) AS total_teachers
                FROM states_education
                """
            ).fetchone()
        )
    return jsonify({"books_by_language": lang_counts, "kaggle_india_govt_schools": state_summary})


@api_bp.get("/syllabus/units")
def list_syllabus_units():
    state = (request.args.get("state") or "Karnataka").strip()
    grade = (request.args.get("grade") or "Class 6").strip()
    subject = (request.args.get("subject") or "All").strip()
    stream = (request.args.get("stream") or "All").strip()
    language = (request.args.get("language") or "All").strip()

    sql = """
        SELECT * FROM syllabus_units
        WHERE grade = ?
          AND (state_scope = ? OR state_scope LIKE 'All States%')
    """
    params: list = [grade, state]
    if stream != "All":
        sql += " AND stream = ?"
        params.append(stream)
    if subject != "All":
        if subject in ("Kannada", "Tamil", "Telugu", "Marathi", "Bengali", "Malayalam", "Gujarati", "Odia", "Punjabi", "Urdu"):
            sql += " AND (subject = ? OR (subject = 'Regional Language' AND language = ?))"
            params.extend([subject, subject])
        else:
            sql += " AND subject = ?"
            params.append(subject)
    if language != "All":
        sql += " AND language = ?"
        params.append(language)
    sql += " ORDER BY CASE WHEN state_scope = ? THEN 0 ELSE 1 END, unit_number, id"
    params.append(state)

    with get_db() as con:
        units = []
        for u in con.execute(sql, params).fetchall():
            u_dict = dict(u)
            u_dict["chapters"] = [
                dict(c)
                for c in con.execute(
                    "SELECT * FROM syllabus_chapters WHERE unit_id = ? ORDER BY chapter_number, id",
                    (u_dict["id"],),
                ).fetchall()
            ]
            units.append(u_dict)
    return jsonify({"state": state, "grade": grade, "subject": subject, "count": len(units), "units": units})


@api_bp.get("/syllabus/chapters/<int:chapter_id>")
def get_syllabus_chapter(chapter_id: int):
    with get_db() as con:
        ch = con.execute("SELECT * FROM syllabus_chapters WHERE id = ?", (chapter_id,)).fetchone()
        if not ch:
            return jsonify({"error": "Chapter not found"}), 404
        unit = con.execute("SELECT * FROM syllabus_units WHERE id = ?", (ch["unit_id"],)).fetchone()
    return jsonify({"chapter": dict(ch), "unit": dict(unit)})


@api_bp.get("/chapters/<int:chapter_id>/download")
def download_chapter_pdf(chapter_id: int):
    with get_db() as con:
        ch = con.execute("SELECT * FROM syllabus_chapters WHERE id = ?", (chapter_id,)).fetchone()
        if not ch:
            return jsonify({"error": "Chapter not found"}), 404
        unit = con.execute("SELECT * FROM syllabus_units WHERE id = ?", (ch["unit_id"],)).fetchone()
    pdf_bytes = generate_chapter_pdf(dict(ch), dict(unit))
    fname = _safe_slug(f"{unit['grade']}_{unit['subject']}_ch{ch['chapter_number']}")
    return Response(
        pdf_bytes,
        mimetype="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{fname}.pdf"'},
    )


@api_bp.get("/syllabus/download")
def download_subject_syllabus_pdf():
    state = (request.args.get("state") or "Karnataka").strip()
    grade = (request.args.get("grade") or "Class 6").strip()
    subject = (request.args.get("subject") or "Science").strip()
    with get_db() as con:
        st_row = con.execute("SELECT board_name FROM states_education WHERE state_name = ?", (state,)).fetchone()
        board = st_row["board_name"] if st_row else "NCERT / State Board"
        units = []
        for u in con.execute(
            """
            SELECT * FROM syllabus_units
            WHERE grade = ? AND (state_scope = ? OR state_scope LIKE 'All States%')
              AND (subject = ? OR (? IN ('Kannada','Tamil','Telugu','Marathi','Bengali','Malayalam','Gujarati','Odia','Punjabi','Urdu') AND subject = 'Regional Language' AND language = ?))
            ORDER BY unit_number, id
            """,
            (grade, state, subject, subject, subject),
        ).fetchall():
            u_dict = dict(u)
            u_dict["chapters"] = [
                dict(c)
                for c in con.execute(
                    "SELECT * FROM syllabus_chapters WHERE unit_id = ? ORDER BY chapter_number, id",
                    (u_dict["id"],),
                ).fetchall()
            ]
            units.append(u_dict)
    pdf_bytes = generate_subject_syllabus_pdf(state, board, grade, subject, units)
    fname = _safe_slug(f"{state}_{grade}_{subject}_syllabus")
    return Response(
        pdf_bytes,
        mimetype="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{fname}.pdf"'},
    )


@api_bp.get("/papers")
def list_papers():
    state = (request.args.get("state") or "All").strip()
    grade = (request.args.get("grade") or "All").strip()
    subject = (request.args.get("subject") or "All").strip()
    language = (request.args.get("language") or "All").strip()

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
    if language != "All":
        sql += " AND language = ?"
        params.append(language)
    sql += " ORDER BY exam_year DESC, id DESC"
    with get_db() as con:
        rows = [dict(r) for r in con.execute(sql, params).fetchall()]
    return jsonify({"count": len(rows), "papers": rows})


@api_bp.get("/papers/<int:paper_id>/download")
def download_paper_pdf(paper_id: int):
    with get_db() as con:
        row = con.execute("SELECT * FROM previous_papers WHERE id = ?", (paper_id,)).fetchone()
        if not row:
            return jsonify({"error": "Question paper not found"}), 404
    pdf_bytes = generate_paper_pdf(dict(row))
    fname = _safe_slug(f"{row['state_name']}_{row['grade']}_{row['subject']}_{row['exam_year']}")
    return Response(
        pdf_bytes,
        mimetype="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{fname}.pdf"'},
    )


@api_bp.get("/chat/status")
def chat_status():
    key = (session.get("gemini_api_key") or os.environ.get("GEMINI_API_KEY") or "").strip()
    configured = bool(key and key != "your_gemini_api_key_here")
    return jsonify({"gemini_configured": configured, "grades_supported": GRADES, "class_subjects": CLASS_SUBJECTS})


@api_bp.post("/chat/config")
def chat_config():
    payload = request.get_json(silent=True) or {}
    key = (payload.get("api_key") or "").strip()
    if key:
        session["gemini_api_key"] = key
        return jsonify({"status": "ok", "gemini_configured": True, "message": "Gemini API key saved for this session."})
    session.pop("gemini_api_key", None)
    return jsonify({"status": "ok", "gemini_configured": bool(os.environ.get("GEMINI_API_KEY")), "message": "Session Gemini key cleared."})


@api_bp.post("/chat")
def chat_endpoint():
    payload = request.get_json(silent=True) or {}
    message = (payload.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Message cannot be empty."}), 400
    grade = (payload.get("grade") or "Class 8").strip()
    subject = (payload.get("subject") or "All Subjects").strip()
    state_name = (payload.get("state_name") or "Karnataka").strip()
    language = (payload.get("language") or "English").strip()

    res = ask_syllabus_tutor(
        message=message,
        grade=grade,
        subject=subject,
        state_name=state_name,
        language=language,
        api_key=session.get("gemini_api_key"),
    )
    with get_db() as con:
        con.execute(
            """
            INSERT INTO chat_history (session_key, user_id, grade, subject, state_name, language, user_message, bot_reply, engine)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                session.get("user", "guest"),
                session.get("user_id"),
                grade,
                subject,
                state_name,
                language,
                message,
                res["reply"],
                res["engine"],
            ),
        )
    return jsonify(res)


@api_bp.post("/translate")
def translate_content():
    payload = request.get_json(silent=True) or {}
    text = (payload.get("text") or "").strip()
    target_language = (payload.get("target_language") or "Kannada").strip()
    subject = (payload.get("subject") or "Social Science").strip()
    grade = (payload.get("grade") or "Class 8").strip()
    if not text:
        return jsonify({"error": "Text to translate is required."}), 400
    result = translate_educational_text(
        text=text,
        target_language=target_language,
        subject=subject,
        grade=grade,
        api_key=session.get("gemini_api_key"),
    )
    return jsonify(result)


@api_bp.get("/notifications")
def list_notifications():
    with get_db() as con:
        rows = [dict(r) for r in con.execute("SELECT * FROM notifications ORDER BY id DESC LIMIT 15").fetchall()]
    return jsonify({"count": len(rows), "notifications": rows})

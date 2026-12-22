"""Main Flask Application for the Multilingual Government School Digital Library."""

import json
import os
import secrets
from pathlib import Path

from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    send_from_directory,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename

from api import api_bp
from database import BASE_DIR, UPLOAD_DIR, get_db, init_db
from i18n import (
    CLASS_SUBJECTS,
    GOVT_BOARDS,
    GRADES,
    LANGUAGES,
    LANGUAGE_BY_NAME,
    RESOURCE_TYPES,
    STREAMS,
    STREAM_SUBJECTS,
    SUBJECTS,
    get_ui_strings,
)
from scripts.extract_kaggle_db import seed_database


def _load_dotenv() -> None:
    """Load key=value pairs from .env into os.environ (ignoring placeholders)."""
    env_file = BASE_DIR / ".env"
    if not env_file.exists():
        return
    for raw_line in env_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key, val = key.strip(), val.strip().strip('"').strip("'")
        if key and val and val != "your_gemini_api_key_here":
            os.environ[key] = val


_load_dotenv()

ALLOWED_DOC_EXTENSIONS = {"pdf", "txt", "md"}
ALLOWED_VIDEO_EXTENSIONS = {"mp4", "webm", "ogg"}

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "govt-multilingual-library-dev-key-2026")
app.config["MAX_CONTENT_LENGTH"] = 32 * 1024 * 1024  # 32 MB max upload
app.register_blueprint(api_bp)


def _log_activity(action: str, details: str = "", user_id: int | None = None, user_name: str | None = None, role: str | None = None) -> None:
    with get_db() as con:
        con.execute(
            "INSERT INTO activity_logs (user_id, user_name, role, action, details) VALUES (?, ?, ?, ?, ?)",
            (
                user_id if user_id is not None else session.get("user_id"),
                user_name or session.get("user_name") or "Guest",
                role or session.get("role") or "guest",
                action,
                details,
            ),
        )


def _ensure_seeded() -> None:
    init_db()
    with get_db() as con:
        count = con.execute("SELECT COUNT(*) FROM states_education").fetchone()[0]
    if count == 0:
        seed_database(download_if_missing=False, reset=False)


_ensure_seeded()


@app.context_processor
def inject_globals():
    ui_lang = session.get("ui_lang", "English")
    lang_meta = LANGUAGE_BY_NAME.get(ui_lang, LANGUAGE_BY_NAME["English"])
    with get_db() as con:
        states_nav = [r["state_name"] for r in con.execute("SELECT state_name FROM states_education ORDER BY state_name").fetchall()]
        notifs = [dict(r) for r in con.execute("SELECT * FROM notifications ORDER BY id DESC LIMIT 4").fetchall()]
    gkey = (session.get("gemini_api_key") or os.environ.get("GEMINI_API_KEY") or "").strip()
    return {
        "ui": get_ui_strings(ui_lang),
        "ui_lang": ui_lang,
        "ui_dir": lang_meta["direction"],
        "all_languages": LANGUAGES,
        "grades": GRADES,
        "streams": STREAMS,
        "stream_subjects": STREAM_SUBJECTS,
        "subjects": SUBJECTS,
        "class_subjects": CLASS_SUBJECTS,
        "govt_boards": GOVT_BOARDS,
        "resource_types": RESOURCE_TYPES,
        "all_states_nav": states_nav,
        "recent_notifications": notifs,
        "gemini_configured": bool(gkey and gkey != "your_gemini_api_key_here"),
    }


def _allowed_file(filename: str, allowed: set[str]) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed


def _require_login():
    if not session.get("user_id"):
        flash("Please log in to access this feature.")
        return redirect(url_for("login"))
    return None


def _require_teacher_or_admin():
    if not session.get("user_id") or session.get("role") not in ("teacher", "admin"):
        flash("Teacher or Administrator access is required.")
        return redirect(url_for("login_teacher"))
    return None


def _require_admin_only():
    if not session.get("user_id") or session.get("role") != "admin":
        flash("Administrator login is required to access this section.")
        return redirect(url_for("login_admin"))
    return None


@app.before_request
def require_login_gate():
    """Instagram-style gate: require Login / Register before accessing Home or any platform page."""
    open_endpoints = {
        "login",
        "login_teacher",
        "login_admin",
        "register",
        "set_ui_language",
        "static",
        "api.health",
    }
    if request.endpoint in open_endpoints or request.endpoint is None:
        return None
    if not session.get("user_id"):
        if request.path.startswith("/api/"):
            return {"error": "Authentication required. Please log in first."}, 401
        return redirect(url_for("login"))
    return None


@app.route("/set-ui-language/<lang_name>")
def set_ui_language(lang_name: str):
    if lang_name in LANGUAGE_BY_NAME:
        session["ui_lang"] = lang_name
    return redirect(request.referrer or url_for("home"))


@app.route("/")
def home():
    with get_db() as con:
        stats = {
            "languages": con.execute("SELECT COUNT(*) FROM languages").fetchone()[0],
            "states": con.execute("SELECT COUNT(*) FROM states_education").fetchone()[0],
            "books": con.execute("SELECT COUNT(*) FROM books").fetchone()[0],
            "full_pdfs": con.execute("SELECT COUNT(*) FROM books WHERE full_pdf_url != ''").fetchone()[0],
            "videos": con.execute("SELECT COUNT(*) FROM videos").fetchone()[0],
            "quizzes": con.execute("SELECT COUNT(*) FROM quizzes").fetchone()[0],
            "kaggle_qa": con.execute("SELECT COUNT(*) FROM kaggle_curriculum_qa").fetchone()[0],
            "syllabus_units": con.execute("SELECT COUNT(*) FROM syllabus_units").fetchone()[0],
            "syllabus_chapters": con.execute("SELECT COUNT(*) FROM syllabus_chapters").fetchone()[0],
            "previous_papers": con.execute("SELECT COUNT(*) FROM previous_papers").fetchone()[0],
            "govt_schools": con.execute("SELECT SUM(govt_schools_total) FROM states_education").fetchone()[0] or 0,
            "total_enrollment": con.execute("SELECT SUM(total_enrollment) FROM states_education").fetchone()[0] or 0,
            "total_teachers": con.execute("SELECT SUM(total_teachers) FROM states_education").fetchone()[0] or 0,
            "students_registered": con.execute("SELECT COUNT(*) FROM users WHERE role = 'student'").fetchone()[0],
        }
        featured_books = [
            dict(r)
            for r in con.execute(
                """
                SELECT id, title, author, language, state_name, board, grade, subject, stream, resource_type, full_pdf_url
                FROM books
                ORDER BY CASE WHEN full_pdf_url != '' THEN 0 ELSE 1 END, id ASC
                LIMIT 8
                """
            ).fetchall()
        ]
        top_states = [
            dict(r)
            for r in con.execute(
                """
                SELECT state_name, board_code, board_name, primary_language,
                       govt_schools_total, govt_library_pct, govt_computer_pct, govt_internet_pct, total_enrollment
                FROM states_education
                WHERE state_name IN ('Karnataka', 'Maharashtra', 'Tamil Nadu', 'Uttar Pradesh', 'Bihar', 'West Bengal', 'Kerala', 'Gujarat', 'Delhi', 'Telangana')
                ORDER BY state_name
                """
            ).fetchall()
        ]
        sample_papers = [
            dict(r)
            for r in con.execute(
                "SELECT id, title, state_name, board, grade, subject, language, exam_year FROM previous_papers ORDER BY id ASC LIMIT 6"
            ).fetchall()
        ]
        sample_videos = [
            dict(r)
            for r in con.execute(
                "SELECT id, title, instructor, language, grade, subject, duration_minutes FROM videos ORDER BY id ASC LIMIT 4"
            ).fetchall()
        ]
        sample_quizzes = [
            dict(r)
            for r in con.execute(
                """
                SELECT q.id, q.title, q.language, q.grade, q.subject, q.board, COUNT(qq.id) AS question_count
                FROM quizzes q LEFT JOIN quiz_questions qq ON qq.quiz_id = q.id
                GROUP BY q.id ORDER BY q.id ASC LIMIT 4
                """
            ).fetchall()
        ]
    return render_template(
        "index.html",
        stats=stats,
        featured_books=featured_books,
        top_states=top_states,
        sample_papers=sample_papers,
        sample_videos=sample_videos,
        sample_quizzes=sample_quizzes,
    )


@app.route("/about")
def about_page():
    with get_db() as con:
        totals = {
            "languages": con.execute("SELECT COUNT(*) FROM languages").fetchone()[0],
            "states": con.execute("SELECT COUNT(*) FROM states_education").fetchone()[0],
            "chapters": con.execute("SELECT COUNT(*) FROM syllabus_chapters").fetchone()[0],
            "books": con.execute("SELECT COUNT(*) FROM books").fetchone()[0],
            "papers": con.execute("SELECT COUNT(*) FROM previous_papers").fetchone()[0],
        }
    return render_template("about.html", totals=totals)


@app.route("/search")
def global_search():
    q = (request.args.get("q") or "").strip()
    like_q = f"%{q.lower()}%"
    results = {"chapters": [], "books": [], "papers": [], "videos": [], "quizzes": [], "states": []}
    if q:
        with get_db() as con:
            results["chapters"] = [
                dict(r)
                for r in con.execute(
                    """
                    SELECT sc.id, sc.chapter_number, sc.chapter_title, su.grade, su.subject, su.state_scope, su.unit_title, sc.official_chapter_pdf_url
                    FROM syllabus_chapters sc
                    JOIN syllabus_units su ON su.id = sc.unit_id
                    WHERE lower(sc.chapter_title) LIKE ? OR lower(su.subject) LIKE ? OR lower(su.unit_title) LIKE ? OR lower(su.grade) LIKE ?
                    LIMIT 20
                    """,
                    (like_q, like_q, like_q, like_q),
                ).fetchall()
            ]
            results["books"] = [
                dict(r)
                for r in con.execute(
                    "SELECT id, title, author, language, grade, subject, board, full_pdf_url FROM books WHERE lower(title) LIKE ? OR lower(keywords) LIKE ? OR lower(subject) LIKE ? OR lower(board) LIKE ? LIMIT 20",
                    (like_q, like_q, like_q, like_q),
                ).fetchall()
            ]
            results["papers"] = [
                dict(r)
                for r in con.execute(
                    "SELECT id, title, state_name, grade, subject, exam_year FROM previous_papers WHERE lower(title) LIKE ? OR lower(subject) LIKE ? OR lower(state_name) LIKE ? LIMIT 10",
                    (like_q, like_q, like_q),
                ).fetchall()
            ]
            results["videos"] = [
                dict(r)
                for r in con.execute(
                    "SELECT id, title, instructor, language, grade, subject FROM videos WHERE lower(title) LIKE ? OR lower(subject) LIKE ? LIMIT 10",
                    (like_q, like_q),
                ).fetchall()
            ]
            results["quizzes"] = [
                dict(r)
                for r in con.execute(
                    "SELECT id, title, language, grade, subject FROM quizzes WHERE lower(title) LIKE ? OR lower(subject) LIKE ? LIMIT 10",
                    (like_q, like_q),
                ).fetchall()
            ]
            results["states"] = [
                dict(r)
                for r in con.execute(
                    "SELECT state_name, board_name, primary_language FROM states_education WHERE lower(state_name) LIKE ? OR lower(board_name) LIKE ? LIMIT 10",
                    (like_q, like_q),
                ).fetchall()
            ]
    return render_template("search.html", q=q, results=results)


@app.route("/register", methods=["GET", "POST"])
def register():
    with get_db() as con:
        states = [r["state_name"] for r in con.execute("SELECT state_name FROM states_education ORDER BY state_name").fetchall()]
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        role = request.form.get("role", "student")
        if role not in ("student", "teacher"):
            role = "student"
        preferred_language = request.form.get("preferred_language", "English")
        if preferred_language not in LANGUAGE_BY_NAME:
            preferred_language = "English"
        state_name = request.form.get("state_name", "Karnataka")
        grade_level = request.form.get("grade_level", "Class 8")
        school_name = request.form.get("school_name", "Government School").strip() or "Government School"

        if not name or not email or len(password) < 6:
            flash("Please fill all required fields (password minimum 6 characters).")
            return render_template("register.html", states=states)

        try:
            with get_db() as con:
                cur = con.execute(
                    """
                    INSERT INTO users (name, email, password, role, preferred_language, state_name, grade_level, school_name)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (name, email, generate_password_hash(password), role, preferred_language, state_name, grade_level, school_name),
                )
                uid = cur.lastrowid
            _log_activity("Registered Account", f"{role.title()} registered from {state_name} ({grade_level})", user_id=uid, user_name=name, role=role)
            flash("Registration successful! Please log in with your credentials.")
            return redirect(url_for("login_teacher" if role == "teacher" else "login"))
        except Exception:
            flash("That email is already registered. Please log in or use another email.")
    return render_template("register.html", states=states)


def _handle_portal_login(portal_role: str, template_name: str):
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        with get_db() as con:
            user = con.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if user and check_password_hash(user["password"], password):
            if portal_role == "admin" and user["role"] != "admin":
                flash("This portal is strictly for Administrators. Please use Student or Teacher Login.")
                return render_template(template_name, portal_role=portal_role)
            if portal_role == "teacher" and user["role"] not in ("teacher", "admin"):
                flash("This portal is for Teachers. Please use the Student Login portal.")
                return render_template(template_name, portal_role=portal_role)

            with get_db() as con:
                con.execute("UPDATE users SET is_logged_in = 1, last_login = CURRENT_TIMESTAMP WHERE id = ?", (user["id"],))
            session["user_id"] = user["id"]
            session["user"] = user["name"]
            session["user_name"] = user["name"]
            session["role"] = user["role"]
            session["user_state"] = user["state_name"]
            session["ui_lang"] = user["preferred_language"]
            _log_activity("Logged In", f"Signed into {portal_role} portal ({user['state_name']})", user_id=user["id"], user_name=user["name"], role=user["role"])
            flash(f"Welcome back, {user['name']} ({user['role'].title()})!")
            if user["role"] == "admin":
                return redirect(url_for("admin_panel"))
            if user["role"] == "teacher":
                return redirect(url_for("teacher_upload"))
            return redirect(url_for("home"))
        flash("Invalid email or password.")
    return render_template(template_name, portal_role=portal_role)


@app.route("/login", methods=["GET", "POST"])
@app.route("/login/student", methods=["GET", "POST"])
def login():
    return _handle_portal_login("student", "login.html")


@app.route("/login/teacher", methods=["GET", "POST"])
def login_teacher():
    return _handle_portal_login("teacher", "login_teacher.html")


@app.route("/login/admin", methods=["GET", "POST"])
def login_admin():
    return _handle_portal_login("admin", "login_admin.html")


@app.route("/logout")
def logout():
    uid = session.get("user_id")
    uname = session.get("user_name")
    urole = session.get("role")
    if uid:
        with get_db() as con:
            con.execute("UPDATE users SET is_logged_in = 0 WHERE id = ?", (uid,))
        _log_activity("Logged Out", "Session ended", user_id=uid, user_name=uname, role=urole)
    ui_lang = session.get("ui_lang", "English")
    session.clear()
    session["ui_lang"] = ui_lang
    flash("You have been logged out.")
    return redirect(url_for("login"))


@app.route("/dashboard")
@app.route("/library")
def dashboard():
    q = (request.args.get("q") or "").strip()
    language = request.args.get("language", "All")
    state = request.args.get("state", "All")
    grade = request.args.get("grade", "All")
    subject = request.args.get("subject", "All")
    resource_type = request.args.get("type", "All")
    saved_only = request.args.get("saved") == "1"

    sql = "SELECT b.* FROM books b WHERE b.is_govt_syllabus = 1"
    params: list = []

    if saved_only and session.get("user_id"):
        sql = "SELECT b.* FROM books b INNER JOIN bookmarks bm ON bm.resource_id = b.id AND bm.resource_type = 'book' AND bm.user_id = ? WHERE b.is_govt_syllabus = 1"
        params.append(session["user_id"])

    if language != "All":
        sql += " AND b.language = ?"
        params.append(language)
    if state != "All":
        sql += " AND b.state_name = ?"
        params.append(state)
    if grade != "All":
        sql += " AND b.grade = ?"
        params.append(grade)
    if subject != "All":
        sql += " AND b.subject = ?"
        params.append(subject)
    if resource_type != "All":
        sql += " AND b.resource_type = ?"
        params.append(resource_type)
    if q:
        sql += " AND (lower(b.title) LIKE ? OR lower(b.author) LIKE ? OR lower(b.keywords) LIKE ? OR lower(b.description) LIKE ? OR lower(b.board) LIKE ?)"
        like_q = f"%{q.lower()}%"
        params.extend([like_q, like_q, like_q, like_q, like_q])

    sql += " ORDER BY b.id DESC"

    with get_db() as con:
        books = [dict(r) for r in con.execute(sql, params).fetchall()]
        states = [r["state_name"] for r in con.execute("SELECT state_name FROM states_education ORDER BY state_name").fetchall()]
        bookmarked_ids = set()
        if session.get("user_id"):
            bookmarked_ids = {
                r["resource_id"]
                for r in con.execute(
                    "SELECT resource_id FROM bookmarks WHERE user_id = ? AND resource_type = 'book'",
                    (session["user_id"],),
                ).fetchall()
            }

    return render_template(
        "dashboard.html",
        books=books,
        states=states,
        q=q,
        language=language,
        state=state,
        grade=grade,
        subject=subject,
        resource_type=resource_type,
        saved_only=saved_only,
        bookmarked_ids=bookmarked_ids,
    )


@app.route("/books/<int:book_id>")
def book_detail(book_id: int):
    with get_db() as con:
        book = con.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        if not book:
            flash("E-book not found.")
            return redirect(url_for("dashboard"))
        con.execute("UPDATE books SET views_count = views_count + 1 WHERE id = ?", (book_id,))
        book_dict = dict(book)

        related_qa = [
            dict(r)
            for r in con.execute(
                "SELECT * FROM kaggle_curriculum_qa WHERE language = ? OR subject = ? LIMIT 6",
                (book_dict["language"], book_dict["subject"]),
            ).fetchall()
        ]
        is_bookmarked = False
        if session.get("user_id"):
            is_bookmarked = (
                con.execute(
                    "SELECT 1 FROM bookmarks WHERE user_id = ? AND resource_type = 'book' AND resource_id = ?",
                    (session["user_id"], book_id),
                ).fetchone()
                is not None
            )
    return render_template("book_detail.html", book=book_dict, related_qa=related_qa, is_bookmarked=is_bookmarked)


@app.route("/books/<int:book_id>/bookmark", methods=["POST"])
def toggle_bookmark(book_id: int):
    guard = _require_login()
    if guard:
        return guard
    with get_db() as con:
        existing = con.execute(
            "SELECT id FROM bookmarks WHERE user_id = ? AND resource_type = 'book' AND resource_id = ?",
            (session["user_id"], book_id),
        ).fetchone()
        if existing:
            con.execute("DELETE FROM bookmarks WHERE id = ?", (existing["id"],))
            flash("Removed from your saved library.")
        else:
            con.execute(
                "INSERT INTO bookmarks (user_id, resource_type, resource_id) VALUES (?, 'book', ?)",
                (session["user_id"], book_id),
            )
            flash("Saved to your personal library!")
    return redirect(request.referrer or url_for("book_detail", book_id=book_id))


@app.route("/uploads/<path:filename>")
def uploaded_file(filename: str):
    return send_from_directory(UPLOAD_DIR, filename)


@app.route("/states")
def states_explorer():
    q = (request.args.get("q") or "").strip().lower()
    selected_state = request.args.get("state", "")
    with get_db() as con:
        rows = con.execute("SELECT * FROM states_education ORDER BY state_name").fetchall()
        states = []
        for r in rows:
            item = dict(r)
            item["supported_languages"] = json.loads(item["supported_languages"])
            if q and q not in item["state_name"].lower() and q not in item["board_name"].lower() and q not in item["primary_language"].lower():
                continue
            states.append(item)

        active_state = None
        state_books = []
        if selected_state:
            match = con.execute("SELECT * FROM states_education WHERE state_name = ?", (selected_state,)).fetchone()
            if match:
                active_state = dict(match)
                active_state["supported_languages"] = json.loads(active_state["supported_languages"])
                state_books = [
                    dict(b)
                    for b in con.execute(
                        "SELECT * FROM books WHERE state_name = ? OR language = ? ORDER BY grade, title",
                        (active_state["state_name"], active_state["primary_language"]),
                    ).fetchall()
                ]

    return render_template(
        "states.html",
        states=states,
        q=request.args.get("q", ""),
        active_state=active_state,
        state_books=state_books,
    )


@app.route("/videos")
def videos():
    q = (request.args.get("q") or "").strip().lower()
    language = request.args.get("language", "All")
    state = request.args.get("state", "All")
    grade = request.args.get("grade", "All")
    subject = request.args.get("subject", "All")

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
        video_list = []
        for r in con.execute(sql, params).fetchall():
            item = dict(r)
            item["lesson_slides"] = json.loads(item["lesson_slides_json"])
            video_list.append(item)
        states = [r["state_name"] for r in con.execute("SELECT state_name FROM states_education ORDER BY state_name").fetchall()]

    return render_template(
        "videos.html",
        videos=video_list,
        states=states,
        q=request.args.get("q", ""),
        language=language,
        state=state,
        grade=grade,
        subject=subject,
    )


@app.route("/quizzes")
def quizzes():
    language = request.args.get("language", "All")
    state = request.args.get("state", "All")
    grade = request.args.get("grade", "All")
    subject = request.args.get("subject", "All")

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
        quiz_list = [dict(r) for r in con.execute(sql, params).fetchall()]
        states = [r["state_name"] for r in con.execute("SELECT state_name FROM states_education ORDER BY state_name").fetchall()]
        attempts = []
        if session.get("user_id"):
            attempts = [
                dict(r)
                for r in con.execute(
                    """
                    SELECT qa.*, q.title AS quiz_title, q.language
                    FROM quiz_attempts qa
                    JOIN quizzes q ON q.id = qa.quiz_id
                    WHERE qa.user_id = ?
                    ORDER BY qa.attempted_at DESC LIMIT 8
                    """,
                    (session["user_id"],),
                ).fetchall()
            ]
    return render_template(
        "quizzes.html",
        quizzes=quiz_list,
        states=states,
        attempts=attempts,
        language=language,
        state=state,
        grade=grade,
        subject=subject,
    )


@app.route("/quizzes/<int:quiz_id>", methods=["GET", "POST"])
def take_quiz(quiz_id: int):
    with get_db() as con:
        quiz = con.execute("SELECT * FROM quizzes WHERE id = ?", (quiz_id,)).fetchone()
        if not quiz:
            flash("Quiz not found.")
            return redirect(url_for("quizzes"))
        questions = [
            dict(r)
            for r in con.execute("SELECT * FROM quiz_questions WHERE quiz_id = ? ORDER BY id", (quiz_id,)).fetchall()
        ]
        result = None
        if request.method == "POST":
            score = 0
            review = []
            submitted = {}
            for q in questions:
                chosen = request.form.get(f"q_{q['id']}", "").upper()
                submitted[str(q["id"])] = chosen
                correct = chosen == q["correct_option"].upper()
                if correct:
                    score += 1
                review.append({"question": q, "chosen": chosen, "is_correct": correct})
            total = len(questions)
            pct = round((score / total) * 100, 1) if total else 0.0
            if session.get("user_id"):
                con.execute(
                    "INSERT INTO quiz_attempts (user_id, quiz_id, score, total_questions, percentage, answers_json) VALUES (?, ?, ?, ?, ?, ?)",
                    (session["user_id"], quiz_id, score, total, pct, json.dumps(submitted)),
                )
            result = {"score": score, "total": total, "percentage": pct, "review": review}

    return render_template("quiz.html", quiz=dict(quiz), questions=questions, result=result)


@app.route("/kaggle-bank")
def kaggle_bank():
    q = (request.args.get("q") or "").strip().lower()
    language = request.args.get("language", "All")
    sql = "SELECT * FROM kaggle_curriculum_qa WHERE 1=1"
    params: list = []
    if language != "All":
        sql += " AND language = ?"
        params.append(language)
    if q:
        sql += " AND (lower(question) LIKE ? OR lower(answer) LIKE ? OR lower(subject) LIKE ?)"
        like_q = f"%{q}%"
        params.extend([like_q, like_q, like_q])
    sql += " LIMIT 40"
    with get_db() as con:
        records = [dict(r) for r in con.execute(sql, params).fetchall()]
    return render_template("kaggle_bank.html", records=records, q=request.args.get("q", ""), language=language)


@app.route("/teacher/upload", methods=["GET", "POST"])
def teacher_upload():
    guard = _require_teacher_or_admin()
    if guard:
        return guard
    with get_db() as con:
        states = [r["state_name"] for r in con.execute("SELECT state_name FROM states_education ORDER BY state_name").fetchall()]

    if request.method == "POST":
        upload_kind = request.form.get("upload_kind", "book")
        language = request.form.get("language", "English")
        lang_meta = LANGUAGE_BY_NAME.get(language)
        if not lang_meta:
            flash("Please choose a supported language.")
            return render_template("teacher_upload.html", states=states)

        state_name = request.form.get("state_name", "Karnataka")
        board = request.form.get("board", "NCERT (Central / KVS / JNV)")
        grade = request.form.get("grade", "Class 8")
        subject = request.form.get("subject", "Science")

        if upload_kind == "book":
            title = request.form.get("title", "").strip()
            author = request.form.get("author", session.get("user_name", "Teacher")).strip()
            resource_type = request.form.get("resource_type", "Teacher Notes")
            keywords = request.form.get("keywords", "").strip()
            description = request.form.get("description", "").strip()
            content_text = request.form.get("content_text", "").strip()

            saved_rel_path = None
            uploaded = request.files.get("attachment")
            if uploaded and uploaded.filename:
                if not _allowed_file(uploaded.filename, ALLOWED_DOC_EXTENSIONS):
                    flash("Only PDF, TXT, or MD files are allowed for e-book attachments.")
                    return render_template("teacher_upload.html", states=states)
                fname = f"{secrets.token_hex(4)}_{secure_filename(uploaded.filename)}"
                dest = UPLOAD_DIR / fname
                uploaded.save(dest)
                saved_rel_path = fname
                if not content_text and fname.lower().endswith((".txt", ".md")):
                    content_text = dest.read_text(encoding="utf-8", errors="replace")[:15000]

            if not title or not description or not content_text:
                flash("Title, description, and study content are required.")
                return render_template("teacher_upload.html", states=states)

            with get_db() as con:
                con.execute(
                    """
                    INSERT INTO books (
                        title, author, language, language_code, state_name, board, grade,
                        subject, resource_type, keywords, description, content_text,
                        file_path, uploaded_by, is_govt_syllabus, source_dataset
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
                    """,
                    (
                        title, author, lang_meta["name"], lang_meta["code"], state_name,
                        board, grade, subject, resource_type, keywords, description,
                        content_text, saved_rel_path, session.get("user_name", "Teacher"),
                        "Teacher Government Syllabus Upload",
                    ),
                )
            flash("Government syllabus e-book/study material published to the library!")
            _log_activity("Uploaded E-Book", f"{title} ({grade} {subject}, {lang_meta['name']})")
            return redirect(url_for("dashboard"))

        elif upload_kind == "video":
            title = request.form.get("video_title", "").strip()
            instructor = request.form.get("instructor", session.get("user_name", "Teacher")).strip()
            duration = int(request.form.get("duration_minutes", 10) or 10)
            description = request.form.get("video_description", "").strip()
            slide_heading = request.form.get("slide_heading", title).strip()
            slide_bullets = [b.strip() for b in request.form.get("slide_bullets", "").splitlines() if b.strip()]
            slide_formula = request.form.get("slide_formula", "").strip()
            video_url = request.form.get("video_url", "").strip()

            vfile = request.files.get("video_file")
            if vfile and vfile.filename and _allowed_file(vfile.filename, ALLOWED_VIDEO_EXTENSIONS):
                fname = f"{secrets.token_hex(4)}_{secure_filename(vfile.filename)}"
                vfile.save(UPLOAD_DIR / fname)
                video_url = url_for("uploaded_file", filename=fname)

            if not title or not description:
                flash("Video title and description are required.")
                return render_template("teacher_upload.html", states=states)

            slides = [
                {
                    "heading": slide_heading or title,
                    "bullets": slide_bullets or [description],
                    "formula": slide_formula or f"{board} • {grade}",
                    "narration": description,
                }
            ]
            with get_db() as con:
                con.execute(
                    """
                    INSERT INTO videos (
                        title, instructor, language, language_code, state_name, board,
                        grade, subject, duration_minutes, keywords, description, video_url,
                        lesson_slides_json, uploaded_by
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        title, instructor, lang_meta["name"], lang_meta["code"],
                        state_name, board, grade, subject, duration,
                        request.form.get("video_keywords", ""), description, video_url,
                        json.dumps(slides, ensure_ascii=False), session.get("user_name", "Teacher"),
                    ),
                )
            flash("Educational video lesson added successfully!")
            _log_activity("Uploaded Video Lesson", f"{title} ({grade} {subject}, {lang_meta['name']})")
            return redirect(url_for("videos"))

        elif upload_kind == "quiz":
            qtitle = request.form.get("quiz_title", "").strip()
            qdesc = request.form.get("quiz_description", "").strip()
            qtext = request.form.get("question_text", "").strip()
            opt_a = request.form.get("option_a", "").strip()
            opt_b = request.form.get("option_b", "").strip()
            opt_c = request.form.get("option_c", "").strip()
            opt_d = request.form.get("option_d", "").strip()
            correct = request.form.get("correct_option", "A").upper()
            explanation = request.form.get("explanation", "").strip()

            if not qtitle or not qtext or not all([opt_a, opt_b, opt_c, opt_d]):
                flash("Quiz title, question, and all 4 options are required.")
                return render_template("teacher_upload.html", states=states)

            with get_db() as con:
                cur = con.execute(
                    """
                    INSERT INTO quizzes (
                        title, language, language_code, state_name, board, grade,
                        subject, description, source_dataset, created_by
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        qtitle, lang_meta["name"], lang_meta["code"], state_name,
                        board, grade, subject, qdesc or f"{board} {grade} {subject} Quiz",
                        "Teacher Syllabus Assessment", session.get("user_name", "Teacher"),
                    ),
                )
                con.execute(
                    """
                    INSERT INTO quiz_questions (
                        quiz_id, question_text, option_a, option_b, option_c,
                        option_d, correct_option, explanation
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (cur.lastrowid, qtext, opt_a, opt_b, opt_c, opt_d, correct, explanation),
                )
            flash("Government syllabus quiz created successfully!")
            _log_activity("Created Quiz", f"{qtitle} ({grade} {subject}, {lang_meta['name']})")
            return redirect(url_for("quizzes"))

    return render_template("teacher_upload.html", states=states)


@app.route("/admin", methods=["GET"])
def admin_panel():
    guard = _require_admin_only()
    if guard:
        return guard
    with get_db() as con:
        books = [dict(r) for r in con.execute("SELECT * FROM books ORDER BY id DESC LIMIT 40").fetchall()]
        videos = [dict(r) for r in con.execute("SELECT id, title, instructor, language, state_name, grade, subject FROM videos ORDER BY id DESC").fetchall()]
        quizzes = [dict(r) for r in con.execute("SELECT id, title, language, state_name, grade, subject FROM quizzes ORDER BY id DESC").fetchall()]
        states = [r["state_name"] for r in con.execute("SELECT state_name FROM states_education ORDER BY state_name").fetchall()]
        lang_stats = [dict(r) for r in con.execute("SELECT language, COUNT(*) AS cnt FROM books GROUP BY language ORDER BY cnt DESC").fetchall()]

        monitor = {
            "students_registered": con.execute("SELECT COUNT(*) FROM users WHERE role = 'student'").fetchone()[0],
            "students_logged_in": con.execute("SELECT COUNT(*) FROM users WHERE role = 'student' AND is_logged_in = 1").fetchone()[0],
            "teachers_registered": con.execute("SELECT COUNT(*) FROM users WHERE role = 'teacher'").fetchone()[0],
            "teachers_logged_in": con.execute("SELECT COUNT(*) FROM users WHERE role = 'teacher' AND is_logged_in = 1").fetchone()[0],
            "total_units": con.execute("SELECT COUNT(*) FROM syllabus_units").fetchone()[0],
            "total_chapters": con.execute("SELECT COUNT(*) FROM syllabus_chapters").fetchone()[0],
        }
        students_list = [
            dict(r)
            for r in con.execute(
                "SELECT id, name, email, state_name, grade_level, school_name, is_logged_in, last_login FROM users WHERE role = 'student' ORDER BY id DESC"
            ).fetchall()
        ]
        teachers_list = [
            dict(r)
            for r in con.execute(
                "SELECT id, name, email, state_name, school_name, is_logged_in, last_login FROM users WHERE role = 'teacher' ORDER BY id DESC"
            ).fetchall()
        ]
        student_activities = [
            dict(r)
            for r in con.execute(
                "SELECT * FROM activity_logs WHERE role = 'student' ORDER BY id DESC LIMIT 25"
            ).fetchall()
        ]
        teacher_activities = [
            dict(r)
            for r in con.execute(
                "SELECT * FROM activity_logs WHERE role = 'teacher' ORDER BY id DESC LIMIT 25"
            ).fetchall()
        ]
        notifications = [
            dict(r)
            for r in con.execute("SELECT * FROM notifications ORDER BY id DESC").fetchall()
        ]
        all_users = [
            dict(r)
            for r in con.execute(
                "SELECT id, name, email, role, preferred_language, state_name, grade_level, school_name, is_logged_in, last_login, created_at FROM users ORDER BY id DESC"
            ).fetchall()
        ]
    return render_template(
        "admin.html",
        books=books,
        videos=videos,
        quizzes=quizzes,
        states=states,
        lang_stats=lang_stats,
        monitor=monitor,
        all_users=all_users,
        students_list=students_list,
        teachers_list=teachers_list,
        student_activities=student_activities,
        teacher_activities=teacher_activities,
        notifications=notifications,
    )


@app.route("/admin/syllabus/add", methods=["POST"])
def admin_add_syllabus():
    guard = _require_admin_only()
    if guard:
        return guard
    state_scope = request.form.get("state_scope", "Karnataka").strip()
    board = request.form.get("board", "DSERT / KTBS Karnataka").strip()
    grade = request.form.get("grade", "Class 6").strip()
    stream = request.form.get("stream", "General (Class 6-10)").strip()
    subject = request.form.get("subject", "Social Science").strip()
    unit_title = request.form.get("unit_title", "").strip()
    language = request.form.get("language", "English").strip()
    full_pdf_url = request.form.get("full_pdf_url", "").strip()
    teacher_thoughts = request.form.get("teacher_thoughts", "").strip()
    chapter_title = request.form.get("chapter_title", "").strip()
    study_notes = request.form.get("study_notes", "").strip()

    if not unit_title or not chapter_title:
        flash("Unit title and Chapter title are required.")
        return redirect(url_for("admin_panel"))

    with get_db() as con:
        next_unit_num = con.execute(
            "SELECT COALESCE(MAX(unit_number), 0) + 1 FROM syllabus_units WHERE grade = ? AND subject = ?",
            (grade, subject),
        ).fetchone()[0]
        cur = con.execute(
            """
            INSERT INTO syllabus_units (
                state_scope, board, grade, stream, subject, unit_number, unit_title,
                book_title, language, official_pdf_url, full_pdf_url, teacher_thoughts, exam_advice
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                state_scope, board, grade, stream, subject, next_unit_num, unit_title,
                unit_title, language, full_pdf_url or "https://ncert.nic.in/textbook.php",
                full_pdf_url, teacher_thoughts or "Official Board-approved syllabus unit.",
                f"Prepared for {state_scope} {grade} {subject} exams.",
            ),
        )
        unit_id = cur.lastrowid
        con.execute(
            """
            INSERT INTO syllabus_chapters (
                unit_id, chapter_number, chapter_title, language, learning_objectives,
                key_concepts, study_notes, teacher_relation_notes, practice_questions,
                official_chapter_pdf_url, source_dataset
            ) VALUES (?, 1, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                unit_id, chapter_title, language,
                f"Understand {chapter_title} under {grade} {subject}.",
                f"{grade} | {subject} | {chapter_title}",
                study_notes or f"Official syllabus notes for {chapter_title}.",
                teacher_thoughts or "Link chapter concepts with textbook exercises.",
                f"Explain the core principles of {chapter_title}.",
                full_pdf_url or "https://ncert.nic.in/textbook.php",
                f"Admin Added Syllabus ({board})",
            ),
        )
    _log_activity("Admin Added Syllabus", f"{state_scope} {grade} {subject}: {unit_title} / {chapter_title}")
    flash(f"New syllabus unit & chapter added for {state_scope} ({grade} {subject})!")
    return redirect(url_for("admin_panel"))


@app.route("/admin/notifications/add", methods=["POST"])
def admin_add_notification():
    guard = _require_admin_only()
    if guard:
        return guard
    title = request.form.get("title", "").strip()
    message = request.form.get("message", "").strip()
    target_role = request.form.get("target_role", "all")
    state_scope = request.form.get("state_scope", "All States")
    if not title or not message:
        flash("Notification title and message are required.")
        return redirect(url_for("admin_panel"))
    with get_db() as con:
        con.execute(
            "INSERT INTO notifications (title, message, target_role, state_scope, created_by) VALUES (?, ?, ?, ?, ?)",
            (title, message, target_role, state_scope, session.get("user_name", "Administrator")),
        )
    _log_activity("Published Notification", f"{title} ({state_scope})")
    flash("Notification broadcast published to users!")
    return redirect(url_for("admin_panel"))


@app.route("/admin/notifications/<int:notif_id>/delete", methods=["POST"])
def admin_delete_notification(notif_id: int):
    guard = _require_admin_only()
    if guard:
        return guard
    with get_db() as con:
        con.execute("DELETE FROM notifications WHERE id = ?", (notif_id,))
    flash("Notification removed.")
    return redirect(url_for("admin_panel"))


@app.route("/admin/books/<int:book_id>/edit", methods=["POST"])
def admin_edit_book(book_id: int):
    guard = _require_teacher_or_admin()
    if guard:
        return guard
    language = request.form.get("language", "English")
    lang_meta = LANGUAGE_BY_NAME.get(language, LANGUAGE_BY_NAME["English"])
    with get_db() as con:
        con.execute(
            """
            UPDATE books SET
                title = ?, author = ?, language = ?, language_code = ?,
                state_name = ?, board = ?, grade = ?, subject = ?, description = ?
            WHERE id = ?
            """,
            (
                request.form.get("title", "").strip(),
                request.form.get("author", "").strip(),
                lang_meta["name"],
                lang_meta["code"],
                request.form.get("state_name", "").strip(),
                request.form.get("board", "").strip(),
                request.form.get("grade", "").strip(),
                request.form.get("subject", "").strip(),
                request.form.get("description", "").strip(),
                book_id,
            ),
        )
    flash(f"Book #{book_id} updated.")
    return redirect(url_for("admin_panel"))


@app.route("/admin/books/<int:book_id>/delete", methods=["POST"])
def admin_delete_book(book_id: int):
    guard = _require_teacher_or_admin()
    if guard:
        return guard
    with get_db() as con:
        con.execute("DELETE FROM books WHERE id = ?", (book_id,))
    flash(f"Book #{book_id} deleted.")
    return redirect(url_for("admin_panel"))


@app.route("/admin/videos/<int:video_id>/delete", methods=["POST"])
def admin_delete_video(video_id: int):
    guard = _require_teacher_or_admin()
    if guard:
        return guard
    with get_db() as con:
        con.execute("DELETE FROM videos WHERE id = ?", (video_id,))
    flash(f"Video #{video_id} deleted.")
    return redirect(url_for("admin_panel"))


@app.route("/admin/quizzes/<int:quiz_id>/delete", methods=["POST"])
def admin_delete_quiz(quiz_id: int):
    guard = _require_teacher_or_admin()
    if guard:
        return guard
    with get_db() as con:
        con.execute("DELETE FROM quizzes WHERE id = ?", (quiz_id,))
    flash(f"Quiz #{quiz_id} deleted.")
    return redirect(url_for("admin_panel"))


@app.route("/syllabus")
def syllabus_navigator():
    state = request.args.get("state") or session.get("user_state", "Karnataka")
    grade = request.args.get("grade", "Class 6")
    if grade not in GRADES:
        grade = "Class 6"

    is_senior = grade in ("Class 11", "Class 12")
    selected_stream = request.args.get("stream")
    if is_senior:
        if selected_stream not in ("Science Stream", "Commerce Stream", "Arts & Humanities Stream"):
            selected_stream = "Science Stream"
    else:
        selected_stream = "General (Class 6-10)"

    with get_db() as con:
        state_row = con.execute("SELECT * FROM states_education WHERE state_name = ?", (state,)).fetchone()
        if not state_row:
            state = "Karnataka"
            state_row = con.execute("SELECT * FROM states_education WHERE state_name = ?", (state,)).fetchone()
        state_info = dict(state_row)
        primary_lang = state_info["primary_language"]

        raw_subjs = STREAM_SUBJECTS.get(selected_stream) if is_senior else CLASS_SUBJECTS.get(grade, SUBJECTS)
        subject_options = []
        if primary_lang in ("Kannada", "Tamil", "Telugu", "Hindi", "English") and primary_lang in raw_subjs:
            subject_options.append(primary_lang)
        for s in raw_subjs:
            if s not in subject_options:
                subject_options.append(s)

        selected_subject = request.args.get("subject")
        if not selected_subject or selected_subject not in subject_options:
            selected_subject = subject_options[0]

        units = []
        unit_rows = con.execute(
            """
            SELECT * FROM syllabus_units
            WHERE grade = ?
              AND (state_scope = ? OR state_scope LIKE 'All States%')
              AND (
                    subject = ?
                 OR (? IN ('Kannada','Tamil','Telugu','Hindi','English') AND subject = 'Regional Language' AND language = ?)
              )
            ORDER BY CASE WHEN unit_title LIKE 'Dataset:%' THEN 0 WHEN state_scope = ? THEN 1 ELSE 2 END, unit_number, id
            """,
            (grade, state, selected_subject, selected_subject, selected_subject, state),
        ).fetchall()

        # Fallback for the 5 language subjects across grades when a specific grade uses state board language syllabus
        if not unit_rows and selected_subject in ("Kannada", "Tamil", "Telugu", "Hindi", "English"):
            unit_rows = con.execute(
                """
                SELECT * FROM syllabus_units
                WHERE subject = ? OR (subject = 'Regional Language' AND language = ?)
                ORDER BY CASE WHEN unit_title LIKE 'Dataset:%' THEN 0 ELSE 1 END, unit_number, id
                """,
                (selected_subject, selected_subject),
            ).fetchall()

        for u in unit_rows:
            u_dict = dict(u)
            u_dict["chapters"] = [
                dict(c)
                for c in con.execute(
                    "SELECT * FROM syllabus_chapters WHERE unit_id = ? ORDER BY chapter_number, id",
                    (u_dict["id"],),
                ).fetchall()
            ]
            units.append(u_dict)

        related_papers = [
            dict(p)
            for p in con.execute(
                "SELECT * FROM previous_papers WHERE grade = ? AND subject = ? ORDER BY exam_year DESC LIMIT 4",
                (grade, selected_subject),
            ).fetchall()
        ]
        related_books = [
            dict(b)
            for b in con.execute(
                "SELECT id, title, language, board, resource_type, full_pdf_url FROM books WHERE grade = ? AND (subject = ? OR language = ?) ORDER BY CASE WHEN full_pdf_url != '' THEN 0 ELSE 1 END LIMIT 8",
                (grade, selected_subject, selected_subject),
            ).fetchall()
        ]

    return render_template(
        "syllabus.html",
        state=state,
        state_info=state_info,
        grade=grade,
        is_senior=is_senior,
        selected_stream=selected_stream,
        subject_options=subject_options,
        selected_subject=selected_subject,
        units=units,
        related_papers=related_papers,
        related_books=related_books,
    )


@app.route("/syllabus/chapter/<int:chapter_id>")
def chapter_detail(chapter_id: int):
    with get_db() as con:
        ch = con.execute("SELECT * FROM syllabus_chapters WHERE id = ?", (chapter_id,)).fetchone()
        if not ch:
            flash("Chapter not found.")
            return redirect(url_for("syllabus_navigator"))
        unit = con.execute("SELECT * FROM syllabus_units WHERE id = ?", (ch["unit_id"],)).fetchone()
        siblings = [
            dict(s)
            for s in con.execute(
                "SELECT id, chapter_number, chapter_title FROM syllabus_chapters WHERE unit_id = ? ORDER BY chapter_number, id",
                (ch["unit_id"],),
            ).fetchall()
        ]
        is_completed = False
        user_note = ""
        if session.get("user_id"):
            is_completed = (
                con.execute(
                    "SELECT 1 FROM reading_progress WHERE user_id = ? AND chapter_id = ?",
                    (session["user_id"], chapter_id),
                ).fetchone()
                is not None
            )
            note_row = con.execute(
                "SELECT note_text FROM student_notes WHERE user_id = ? AND chapter_id = ? ORDER BY id DESC LIMIT 1",
                (session["user_id"], chapter_id),
            ).fetchone()
            if note_row:
                user_note = note_row["note_text"]
    return render_template(
        "chapter_detail.html",
        chapter=dict(ch),
        unit=dict(unit),
        siblings=siblings,
        is_completed=is_completed,
        user_note=user_note,
    )


@app.route("/syllabus/chapter/<int:chapter_id>/complete", methods=["POST"])
def toggle_chapter_complete(chapter_id: int):
    guard = _require_login()
    if guard:
        return guard
    marked_complete = False
    with get_db() as con:
        existing = con.execute(
            "SELECT id FROM reading_progress WHERE user_id = ? AND chapter_id = ?",
            (session["user_id"], chapter_id),
        ).fetchone()
        if existing:
            con.execute("DELETE FROM reading_progress WHERE id = ?", (existing["id"],))
            flash("Chapter marked as in-progress.")
        else:
            con.execute(
                "INSERT INTO reading_progress (user_id, chapter_id, status) VALUES (?, ?, 'completed')",
                (session["user_id"], chapter_id),
            )
            flash("Great job! Chapter marked as completed.")
            marked_complete = True
    if marked_complete:
        _log_activity("Completed Chapter", f"Chapter ID #{chapter_id}")
    return redirect(url_for("chapter_detail", chapter_id=chapter_id))


@app.route("/syllabus/chapter/<int:chapter_id>/note", methods=["POST"])
def save_chapter_note(chapter_id: int):
    guard = _require_login()
    if guard:
        return guard
    note_text = request.form.get("note_text", "").strip()
    if not note_text:
        flash("Note cannot be empty.")
        return redirect(url_for("chapter_detail", chapter_id=chapter_id))
    with get_db() as con:
        con.execute("DELETE FROM student_notes WHERE user_id = ? AND chapter_id = ?", (session["user_id"], chapter_id))
        con.execute(
            "INSERT INTO student_notes (user_id, chapter_id, note_text) VALUES (?, ?, ?)",
            (session["user_id"], chapter_id, note_text),
        )
    _log_activity("Saved Personal Note", f"Chapter ID #{chapter_id}")
    flash("Your personal revision note has been saved!")
    return redirect(url_for("chapter_detail", chapter_id=chapter_id))


@app.route("/student/hub")
def student_hub():
    guard = _require_login()
    if guard:
        return guard
    uid = session["user_id"]
    with get_db() as con:
        completed = [
            dict(r)
            for r in con.execute(
                """
                SELECT sc.id, sc.chapter_number, sc.chapter_title, su.grade, su.subject, rp.updated_at
                FROM reading_progress rp
                JOIN syllabus_chapters sc ON sc.id = rp.chapter_id
                JOIN syllabus_units su ON su.id = sc.unit_id
                WHERE rp.user_id = ?
                ORDER BY rp.updated_at DESC
                """,
                (uid,),
            ).fetchall()
        ]
        notes = [
            dict(r)
            for r in con.execute(
                """
                SELECT sn.note_text, sn.updated_at, sc.id AS chapter_id, sc.chapter_title, su.grade, su.subject
                FROM student_notes sn
                JOIN syllabus_chapters sc ON sc.id = sn.chapter_id
                JOIN syllabus_units su ON su.id = sc.unit_id
                WHERE sn.user_id = ?
                ORDER BY sn.updated_at DESC
                """,
                (uid,),
            ).fetchall()
        ]
        bookmarks = [
            dict(r)
            for r in con.execute(
                """
                SELECT b.id, b.title, b.language, b.grade, b.subject, b.full_pdf_url
                FROM bookmarks bm
                JOIN books b ON b.id = bm.resource_id
                WHERE bm.user_id = ? AND bm.resource_type = 'book'
                ORDER BY bm.id DESC
                """,
                (uid,),
            ).fetchall()
        ]
        attempts = [
            dict(r)
            for r in con.execute(
                """
                SELECT qa.*, q.title AS quiz_title, q.language
                FROM quiz_attempts qa
                JOIN quizzes q ON q.id = qa.quiz_id
                WHERE qa.user_id = ?
                ORDER BY qa.attempted_at DESC LIMIT 10
                """,
                (uid,),
            ).fetchall()
        ]
    return render_template("student_hub.html", completed=completed, notes=notes, bookmarks=bookmarks, attempts=attempts)


@app.route("/flashcards")
def flashcards_page():
    grade = request.args.get("grade", "All")
    subject = request.args.get("subject", "All")
    language = request.args.get("language", "All")

    cards = []
    with get_db() as con:
        sql = """
            SELECT sc.id, sc.chapter_title, sc.key_concepts, sc.teacher_relation_notes,
                   su.grade, su.subject, sc.language
            FROM syllabus_chapters sc
            JOIN syllabus_units su ON su.id = sc.unit_id
            WHERE 1=1
        """
        params: list = []
        if grade != "All":
            sql += " AND su.grade = ?"
            params.append(grade)
        if subject != "All":
            sql += " AND su.subject = ?"
            params.append(subject)
        if language != "All":
            sql += " AND sc.language = ?"
            params.append(language)
        sql += " ORDER BY RANDOM() LIMIT 12"
        for r in con.execute(sql, params).fetchall():
            cards.append({
                "id": r["id"],
                "front": f"{r['grade']} • {r['subject']}: {r['chapter_title']}",
                "back": f"{r['key_concepts']}\n\n{r['teacher_relation_notes']}",
                "language": r["language"],
            })

        # Add Kaggle NCERT Q&A flashcards too
        qa_sql = "SELECT question, answer, subject, grade, language FROM kaggle_curriculum_qa WHERE 1=1"
        qa_params: list = []
        if language != "All":
            qa_sql += " AND language = ?"
            qa_params.append(language)
        if subject != "All":
            qa_sql += " AND subject = ?"
            qa_params.append(subject)
        qa_sql += " ORDER BY RANDOM() LIMIT 8"
        for q in con.execute(qa_sql, qa_params).fetchall():
            cards.append({
                "id": 0,
                "front": f"[NCERT QA • {q['subject']}] {q['question']}",
                "back": q["answer"],
                "language": q["language"],
            })

    return render_template("flashcards.html", cards=cards, grade=grade, subject=subject, language=language)


@app.route("/papers")
def previous_papers():
    state = request.args.get("state", "All")
    grade = request.args.get("grade", "All")
    subject = request.args.get("subject", "All")
    language = request.args.get("language", "All")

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
        papers = [dict(r) for r in con.execute(sql, params).fetchall()]
    return render_template("papers.html", papers=papers, state=state, grade=grade, subject=subject, language=language)


@app.route("/chatbot")
def chatbot_page():
    with get_db() as con:
        history = [
            dict(r)
            for r in con.execute(
                "SELECT * FROM chat_history ORDER BY id DESC LIMIT 12"
            ).fetchall()
        ]
    return render_template("chatbot.html", history=list(reversed(history)))


@app.route("/api-docs")
def api_docs():
    return render_template("api_docs.html")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(debug=True, host="127.0.0.1", port=port)

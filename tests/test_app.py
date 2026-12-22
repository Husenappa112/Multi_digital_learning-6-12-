"""End-to-end test suite for 5 Languages, 5 States, Classes 6-10 Dataset PDFs, Login-First Gate, and 3 Admins."""

import sys
from pathlib import Path

import pytest

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import app
from database import get_db


@pytest.fixture()
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def _login_student(client):
    return client.post("/login", data={"email": "student@govschool.edu.in", "password": "student123"}, follow_redirects=True)


def _login_teacher(client):
    return client.post("/login/teacher", data={"email": "teacher@govschool.edu.in", "password": "teacher123"}, follow_redirects=True)


def _login_admin(client, email: str = "shivakumar.crb446@gmail.com", password: str = "Shivu@8050"):
    return client.post("/login/admin", data={"email": email, "password": password}, follow_redirects=True)


def test_five_languages_five_states_and_dataset_only():
    with get_db() as con:
        langs = sorted(r[0] for r in con.execute("SELECT name FROM languages").fetchall())
        states = sorted(r[0] for r in con.execute("SELECT state_name FROM states_education").fetchall())
        books = con.execute("SELECT COUNT(*) FROM books WHERE is_govt_syllabus = 1").fetchone()[0]
        videos = con.execute("SELECT COUNT(*) FROM videos").fetchone()[0]
        quizzes = con.execute("SELECT COUNT(*) FROM quizzes").fetchone()[0]
        qa = con.execute("SELECT COUNT(*) FROM kaggle_curriculum_qa").fetchone()[0]
        ds_units = con.execute("SELECT COUNT(*) FROM syllabus_units").fetchone()[0]
        ds_chapters = con.execute("SELECT COUNT(*) FROM syllabus_chapters").fetchone()[0]
        bad_grades = con.execute("SELECT COUNT(*) FROM syllabus_units WHERE grade IN ('Class 11', 'Class 12')").fetchone()[0]
        admins = sorted(r[0] for r in con.execute("SELECT email FROM users WHERE role = 'admin'").fetchall())

    assert langs == ["English", "Hindi", "Kannada", "Tamil", "Telugu"]
    assert states == ["Andhra Pradesh", "Delhi", "Karnataka", "Tamil Nadu", "Telangana"]
    assert books == 13
    assert videos == 5
    assert quizzes == 5
    assert qa == 0
    assert ds_units == 13
    assert ds_chapters == 73
    assert bad_grades == 0
    assert admins == ["hemanthn6443@gmail.com", "kishormirjkar027@gmail.com", "shivakumar.crb446@gmail.com"]


def test_login_first_gate_and_removed_routes(client):
    for path in ["/", "/library", "/syllabus", "/about", "/admin"]:
        r = client.get(path)
        assert r.status_code == 302
        assert "/login" in r.location

    assert client.get("/login").status_code == 200
    assert client.get("/login/teacher").status_code == 200
    assert client.get("/login/admin").status_code == 200
    assert client.get("/register").status_code == 200
    assert client.get("/api/health").status_code == 200


def test_three_admins_and_registered_emails_in_admin_console(client):
    for email, pwd in [
        ("shivakumar.crb446@gmail.com", "Shivu@8050"),
        ("Hemanthn6443@gmail.com", "Hemanth@123"),
        ("Kishormirjkar027@gmail.com", "Kishore@123"),
    ]:
        res = _login_admin(client, email, pwd)
        assert res.status_code == 200
        html = res.get_data(as_text=True)
        assert "All Registered Users &amp; Emails" in html
        assert "student@govschool.edu.in" in html
        assert "teacher@govschool.edu.in" in html
        client.get("/logout")


def test_authenticated_pages_no_chatbot_no_class11_12(client):
    _login_student(client)
    for route in ["/", "/about", "/library", "/syllabus", "/videos", "/quizzes", "/states", "/student/hub", "/api-docs"]:
        res = client.get(route)
        assert res.status_code == 200, f"Route {route} failed"

    # Question Papers nav item is removed
    home_html = client.get("/").get_data(as_text=True)
    assert "/papers" not in home_html

    # Removed chatbot / flashcards / kaggle-bank / papers routes must return 404
    for removed in ["/chatbot", "/flashcards", "/kaggle-bank", "/papers", "/api/kaggle-qa", "/api/papers"]:
        assert client.get(removed).status_code == 404
    assert client.post("/api/chat", json={"message": "hi"}).status_code == 404

    # Syllabus metadata strictly Classes 6 to 10
    meta = client.get("/api/syllabus").get_json()
    assert meta["grades"] == ["Class 6", "Class 7", "Class 8", "Class 9", "Class 10"]
    assert "streams" not in meta

    # Switch UI language to Kannada
    res_kn = client.get("/set-ui-language/Kannada", follow_redirects=True)
    assert res_kn.status_code == 200
    assert "ಸರ್ಕಾರಿ ಶಾಲಾ ಡಿಜಿಟಲ್ ಗ್ರಂಥಾಲಯ" in res_kn.get_data(as_text=True)

    # Relaxed filtering in /library (matching screenshot scenario) & universal /search always return results + 5-language YouTube links
    lib_relaxed = client.get("/library?q=&language=Hindi&state=Karnataka&grade=Class+10&subject=Social+Science").get_data(as_text=True)
    assert "youtube.com/results?search_query=" in lib_relaxed
    assert "closest matching dataset resource" in lib_relaxed

    srch = client.get("/search?q=Trigonometry").get_data(as_text=True)
    assert "youtube.com/results?search_query=" in srch
    assert "Official PDF" in srch or "Dataset" in srch


def test_dataset_unit_wise_syllabus_and_real_pdf_serving(client):
    _login_student(client)

    # Class 10 English shows uploaded dataset units & chapters + 5-language YouTube links
    en10 = client.get("/syllabus?state=Karnataka&grade=Class+10&subject=English").get_data(as_text=True)
    assert "Class 10 English — Unit-Wise Official Chapters (Units 1–6)" in en10
    assert "Class 10 English First Language — Part 1 (2025-26)" in en10
    assert "Related YouTube Video Lessons for This Unit (All 5 Languages)" in en10
    assert "youtube.com/results?search_query=" in en10

    # Class 9 Tamil Science shows uploaded Tamil Medium Part 1
    ta9 = client.get("/syllabus?state=Tamil+Nadu&grade=Class+9&subject=Science").get_data(as_text=True)
    assert "Class 9 Science (Tamil Medium) — Part 1 (2025-26)" in ta9

    # Class 10 Telugu Social Science shows Telugu SS Part 1
    te10 = client.get("/syllabus?state=Andhra+Pradesh&grade=Class+10&subject=Social+Science").get_data(as_text=True)
    assert "Class 10 Social Science (Telugu Medium) — Part 1 (2025-26)" in te10

    # Real chapter PDF download returns official %PDF bytes
    units = client.get("/api/syllabus/units?grade=Class+10&subject=English").get_json()["units"]
    ch_id = units[0]["chapters"][0]["id"]
    ch_pdf = client.get(f"/api/chapters/{ch_id}/download")
    assert ch_pdf.status_code == 200
    assert ch_pdf.data.startswith(b"%PDF")

    # Direct PDF static serving
    pdf_res = client.get("/static/dataset_pdfs/english10/a1.pdf")
    assert pdf_res.status_code == 200
    assert pdf_res.data.startswith(b"%PDF")


def test_books_download_and_deterministic_translator(client):
    _login_student(client)
    books = client.get("/api/books").get_json()["books"]
    assert len(books) == 13
    book_id = books[0]["id"]
    assert client.get(f"/books/{book_id}").status_code == 200

    pdf_res = client.get(f"/api/books/{book_id}/download?format=pdf")
    assert pdf_res.status_code == 200 and pdf_res.data.startswith(b"%PDF")

    # Deterministic 5-language converter works without any external API key
    for lang in ["Kannada", "Hindi", "Telugu", "Tamil", "English"]:
        tr = client.post("/api/translate", json={"target_language": lang, "subject": "Social Science", "grade": "Class 10"})
        assert tr.status_code == 200
        payload = tr.get_json()
        assert payload["target_language"] == lang
        assert len(payload["translated_text"]) > 10


def test_quiz_submission_and_teacher_admin_crud(client):
    _login_student(client)
    quizzes = client.get("/api/quizzes").get_json()["quizzes"]
    qz_id = quizzes[0]["id"]
    with get_db() as con:
        rows = con.execute("SELECT id, correct_option FROM quiz_questions WHERE quiz_id = ?", (qz_id,)).fetchall()
    answers = {str(r["id"]): r["correct_option"] for r in rows}
    submit_res = client.post(f"/api/quizzes/{qz_id}/submit", json={"answers": answers})
    assert submit_res.status_code == 200 and submit_res.get_json()["percentage"] == 100.0

    # Teacher login + upload + blocked from Admin panel
    _login_teacher(client)
    assert client.get("/teacher/upload").status_code == 200
    assert client.get("/admin").status_code == 302

    # Reject non-government board or Class 11 via API
    bad_board = client.post("/api/books", json={"title": "Private", "author": "X", "language": "English", "state_name": "Karnataka", "board": "Private Coaching", "grade": "Class 8", "subject": "Science", "description": "D", "content_text": "C"})
    assert bad_board.status_code == 400
    bad_grade = client.post("/api/books", json={"title": "PUC", "author": "X", "language": "English", "state_name": "Karnataka", "board": "NCERT", "grade": "Class 11", "subject": "Science", "description": "D", "content_text": "C"})
    assert bad_grade.status_code == 400

    # Create, update, delete valid Class 6-10 govt-syllabus book
    good = client.post("/api/books", json={"title": "DSERT Class 8 Atoms", "author": "Teacher", "language": "English", "state_name": "Karnataka", "board": "DSERT / KTBS Karnataka", "grade": "Class 8", "subject": "Science", "description": "Notes", "content_text": "Atoms."})
    assert good.status_code == 201
    bid = good.get_json()["book"]["id"]
    assert client.put(f"/api/books/{bid}", json={"title": "DSERT Class 8 Atoms v2"}).status_code == 200
    assert client.delete(f"/api/books/{bid}").status_code == 200


def test_registration_shows_in_admin(client):
    with get_db() as con:
        con.execute("DELETE FROM users WHERE email = 'ravi_test_student@govschool.edu.in'")
    reg = client.post(
        "/register",
        data={
            "name": "Ravi Kumar",
            "email": "ravi_test_student@govschool.edu.in",
            "password": "password123",
            "role": "student",
            "preferred_language": "Telugu",
            "state_name": "Karnataka",
            "grade_level": "Class 10",
            "school_name": "Govt High School Ballari",
        },
        follow_redirects=True,
    )
    assert reg.status_code == 200
    assert "Registration successful" in reg.get_data(as_text=True)

    _login_admin(client)
    adm_html = client.get("/admin").get_data(as_text=True)
    assert "ravi_test_student@govschool.edu.in" in adm_html

    with get_db() as con:
        con.execute("DELETE FROM users WHERE email = 'ravi_test_student@govschool.edu.in'")

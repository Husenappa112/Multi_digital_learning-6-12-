"""End-to-end test suite for 5 Languages, Login-First Gate, 3 Admins, Dataset Shivu Unit PDFs, and Gemini Chatbot."""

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


def test_five_languages_and_dataset_shivu_seeded():
    with get_db() as con:
        langs = sorted(r[0] for r in con.execute("SELECT name FROM languages").fetchall())
        states = con.execute("SELECT COUNT(*) FROM states_education").fetchone()[0]
        books = con.execute("SELECT COUNT(*) FROM books WHERE is_govt_syllabus = 1").fetchone()[0]
        videos = con.execute("SELECT COUNT(*) FROM videos").fetchone()[0]
        quizzes = con.execute("SELECT COUNT(*) FROM quizzes").fetchone()[0]
        qa = con.execute("SELECT COUNT(*) FROM kaggle_curriculum_qa").fetchone()[0]
        ds_units = con.execute("SELECT COUNT(*) FROM syllabus_units WHERE unit_title LIKE 'Dataset:%'").fetchone()[0]
        ds_chapters = con.execute("SELECT COUNT(*) FROM syllabus_chapters WHERE source_dataset = 'Uploaded Dataset (dataset shivu)'").fetchone()[0]
        admins = sorted(r[0] for r in con.execute("SELECT email FROM users WHERE role = 'admin'").fetchall())

    assert langs == ["English", "Hindi", "Kannada", "Tamil", "Telugu"]
    assert states == 36
    assert books >= 50
    assert videos == 5
    assert quizzes == 5
    assert qa >= 200
    assert ds_units == 13
    assert ds_chapters == 73
    assert admins == ["hemanthn6443@gmail.com", "kishormirjkar027@gmail.com", "shivakumar.crb446@gmail.com"]


def test_login_first_gate_like_instagram(client):
    # Unauthenticated visitor hitting Home or Library must be redirected to Login first
    for path in ["/", "/library", "/syllabus", "/papers", "/chatbot", "/about", "/admin"]:
        r = client.get(path)
        assert r.status_code == 302
        assert "/login" in r.location

    # Public login/register pages render cleanly
    assert client.get("/login").status_code == 200
    assert client.get("/login/teacher").status_code == 200
    assert client.get("/login/admin").status_code == 200
    assert client.get("/register").status_code == 200
    assert client.get("/api/health").status_code == 200


def test_three_admins_and_registered_emails_in_admin_console(client):
    # Verify all 3 exact Admin logins work (including mixed-case email input)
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


def test_authenticated_pages_and_5_languages(client):
    _login_student(client)
    for route in ["/", "/about", "/library", "/syllabus", "/papers", "/flashcards", "/videos", "/quizzes", "/states", "/kaggle-bank", "/chatbot", "/student/hub", "/api-docs"]:
        res = client.get(route)
        assert res.status_code == 200, f"Route {route} failed"

    # Switch UI language to Kannada
    res_kn = client.get("/set-ui-language/Kannada", follow_redirects=True)
    assert res_kn.status_code == 200
    assert "ಸರ್ಕಾರಿ ಶಾಲಾ ಡಿಜಿಟಲ್ ಗ್ರಂಥಾಲಯ" in res_kn.get_data(as_text=True)


def test_dataset_shivu_unit_wise_syllabus_and_pdf_serving(client):
    _login_student(client)
    # Class 10 English shows Dataset Unit-Wise Chapters (a1..a6) and 10th Eng FL Part 1
    en10 = client.get("/syllabus?state=Karnataka&grade=Class+10&subject=English").get_data(as_text=True)
    assert "Dataset: Class 10 English Unit-Wise Chapters" in en10
    assert "Dataset: Class 10 English First Language Part 1 (2025-26)" in en10

    # Class 9 Tamil Science shows Tamil Medium Part 1
    ta9 = client.get("/syllabus?state=Karnataka&grade=Class+9&subject=Science").get_data(as_text=True)
    assert "9th Tamil Science Part-1 2025-26" in ta9

    # Class 10 Telugu Social Science shows Telugu SS Part 1
    te10 = client.get("/syllabus?state=Karnataka&grade=Class+10&subject=Social+Science").get_data(as_text=True)
    assert "10th Telugu SS Part-1 2025-26" in te10

    # Direct PDF static serving from dataset shivu
    pdf_res = client.get("/static/dataset_pdfs/english10/a1.pdf")
    assert pdf_res.status_code == 200
    assert pdf_res.data.startswith(b"%PDF")


def test_search_filter_read_and_pdf_download(client):
    _login_student(client)
    res = client.get("/library?language=Kannada&grade=Class+8")
    assert res.status_code == 200

    book_id = client.get("/api/books?language=Kannada").get_json()["books"][0]["id"]
    assert client.get(f"/books/{book_id}").status_code == 200

    pdf_res = client.get(f"/api/books/{book_id}/download?format=pdf")
    assert pdf_res.status_code == 200 and pdf_res.data.startswith(b"%PDF")

    txt_res = client.get(f"/api/books/{book_id}/download?format=txt")
    assert txt_res.status_code == 200 and "SYLLABUS CONTENT:" in txt_res.get_data(as_text=True)


def test_quiz_submission_and_teacher_admin_crud(client):
    _login_student(client)
    quizzes = client.get("/api/quizzes").get_json()["quizzes"]
    qz_id = quizzes[0]["id"]
    q_data = client.get(f"/api/quizzes/{qz_id}").get_json()
    answers = {str(q["id"]): q["correct_option"] for q in q_data["questions"]}
    submit_res = client.post(f"/api/quizzes/{qz_id}/submit", json={"answers": answers})
    assert submit_res.status_code == 200 and submit_res.get_json()["percentage"] == 100.0

    # Teacher login + upload + blocked from Admin panel
    _login_teacher(client)
    assert client.get("/teacher/upload").status_code == 200
    assert client.get("/admin").status_code == 302

    # Reject non-government board via API
    bad = client.post("/api/books", json={"title": "Private", "author": "X", "language": "English", "state_name": "Karnataka", "board": "Private Coaching", "grade": "Class 8", "subject": "Science", "description": "D", "content_text": "C"})
    assert bad.status_code == 400

    # Create, update, delete valid govt-syllabus book
    good = client.post("/api/books", json={"title": "DSERT Class 8 Atoms", "author": "Teacher", "language": "English", "state_name": "Karnataka", "board": "DSERT / KTBS Karnataka", "grade": "Class 8", "subject": "Science", "description": "Notes", "content_text": "Atoms."})
    assert good.status_code == 201
    bid = good.get_json()["book"]["id"]
    assert client.put(f"/api/books/{bid}", json={"title": "DSERT Class 8 Atoms v2"}).status_code == 200
    assert client.delete(f"/api/books/{bid}").status_code == 200


def test_registration_shows_in_admin_and_gemini_chatbot(client):
    with get_db() as con:
        con.execute("DELETE FROM users WHERE email = 'ravi_test_student@govschool.edu.in'")
    # Register new student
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

    # Admin sees the newly registered email in Admin Console
    _login_admin(client)
    adm_html = client.get("/admin").get_data(as_text=True)
    assert "ravi_test_student@govschool.edu.in" in adm_html

    # Test Gemini AI Chatbot live response
    chat_res = client.post(
        "/api/chat",
        json={"message": "Define Ohm's law in one sentence.", "grade": "Class 10", "subject": "Science", "state_name": "Karnataka", "language": "English"},
    )
    assert chat_res.status_code == 200
    chat_data = chat_res.get_json()
    assert chat_data["gemini_configured"] is True
    assert "gemini:" in chat_data["engine"]
    assert len(chat_data["reply"]) > 10

    with get_db() as con:
        con.execute("DELETE FROM users WHERE email = 'ravi_test_student@govschool.edu.in'")

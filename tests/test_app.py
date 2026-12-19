"""End-to-end test suite for Database, Kaggle ETL, Web Routes, Auth, Downloads, and REST API."""

import json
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


def _login(client, email: str, password: str):
    return client.post("/login", data={"email": email, "password": password}, follow_redirects=True)


def test_kaggle_seeded_database():
    with get_db() as con:
        langs = con.execute("SELECT COUNT(*) FROM languages").fetchone()[0]
        states = con.execute("SELECT COUNT(*) FROM states_education").fetchone()[0]
        books = con.execute("SELECT COUNT(*) FROM books WHERE is_govt_syllabus = 1").fetchone()[0]
        videos = con.execute("SELECT COUNT(*) FROM videos").fetchone()[0]
        quizzes = con.execute("SELECT COUNT(*) FROM quizzes").fetchone()[0]
        qa = con.execute("SELECT COUNT(*) FROM kaggle_curriculum_qa").fetchone()[0]
        ka = con.execute("SELECT * FROM states_education WHERE state_name = 'Karnataka'").fetchone()

    assert langs >= 12
    assert states == 36
    assert books >= 25
    assert videos >= 12
    assert quizzes >= 12
    assert qa >= 200
    assert ka is not None
    assert ka["board_code"] == "DSERT-KA"
    assert ka["govt_schools_total"] > 0


def test_public_pages_and_12_languages(client):
    for route in ["/", "/library", "/states", "/videos", "/quizzes", "/kaggle-bank", "/api-docs"]:
        res = client.get(route)
        assert res.status_code == 200, f"Route {route} failed"

    # Switch UI language to Kannada & Urdu (RTL)
    res_kn = client.get("/set-ui-language/Kannada", follow_redirects=True)
    assert res_kn.status_code == 200
    assert "ಸರ್ಕಾರಿ ಶಾಲಾ ಡಿಜಿಟಲ್ ಗ್ರಂಥಾಲಯ" in res_kn.get_data(as_text=True)

    res_ur = client.get("/set-ui-language/Urdu", follow_redirects=True)
    assert 'dir="rtl"' in res_ur.get_data(as_text=True)


def test_search_filter_read_and_pdf_download(client):
    res = client.get("/library?language=Kannada&grade=Class+8")
    html = res.get_data(as_text=True)
    assert res.status_code == 200
    assert "ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳು" in html or "ಜೀವಕೋಶ" in html

    # Read online
    books_res = client.get("/api/books?language=Kannada")
    book_id = books_res.get_json()["books"][0]["id"]
    detail = client.get(f"/books/{book_id}")
    assert detail.status_code == 200

    # Download real PDF & TXT
    pdf_res = client.get(f"/api/books/{book_id}/download?format=pdf")
    assert pdf_res.status_code == 200
    assert pdf_res.mimetype == "application/pdf"
    assert pdf_res.data.startswith(b"%PDF")

    txt_res = client.get(f"/api/books/{book_id}/download?format=txt")
    assert txt_res.status_code == 200
    assert "SYLLABUS CONTENT:" in txt_res.get_data(as_text=True)


def test_quiz_submission_and_api(client):
    _login(client, "student@govschool.edu.in", "student123")
    quizzes = client.get("/api/quizzes").get_json()["quizzes"]
    qz_id = quizzes[0]["id"]
    q_data = client.get(f"/api/quizzes/{qz_id}").get_json()
    answers = {str(q["id"]): q["correct_option"] for q in q_data["questions"]}

    submit_res = client.post(f"/api/quizzes/{qz_id}/submit", json={"answers": answers})
    assert submit_res.status_code == 200
    payload = submit_res.get_json()
    assert payload["score"] == payload["total"]
    assert payload["percentage"] == 100.0


def test_teacher_upload_api_crud_and_govt_board_guard(client):
    # Unauthenticated POST must be blocked
    unauth = client.post("/api/books", json={"title": "Test"})
    assert unauth.status_code == 403

    # Log in as teacher
    _login(client, "teacher@govschool.edu.in", "teacher123")

    # Reject non-government board
    bad = client.post(
        "/api/books",
        json={
            "title": "Private Commercial Guide",
            "author": "Private Press",
            "language": "English",
            "state_name": "Karnataka",
            "board": "Private Coaching Institute",
            "grade": "Class 8",
            "subject": "Science",
            "description": "Test",
            "content_text": "Test content",
        },
    )
    assert bad.status_code == 400

    # Create valid government syllabus book
    good = client.post(
        "/api/books",
        json={
            "title": "DSERT Class 8 Atoms & Molecules",
            "author": "Govt Teacher",
            "language": "English",
            "state_name": "Karnataka",
            "board": "DSERT / KTBS Karnataka",
            "grade": "Class 8",
            "subject": "Science",
            "description": "Government syllabus science notes.",
            "content_text": "Atoms combine to form molecules.",
        },
    )
    assert good.status_code == 201
    new_id = good.get_json()["book"]["id"]

    # Update book
    upd = client.put(f"/api/books/{new_id}", json={"title": "DSERT Class 8 Atoms Updated"})
    assert upd.status_code == 200
    assert upd.get_json()["book"]["title"] == "DSERT Class 8 Atoms Updated"

    # Delete book
    dele = client.delete(f"/api/books/{new_id}")
    assert dele.status_code == 200


def test_rest_api_endpoints(client):
    assert client.get("/api/health").get_json()["govt_syllabus_only"] is True
    assert client.get("/api/languages").get_json()["count"] >= 12
    assert client.get("/api/states").get_json()["count"] == 36
    assert client.get("/api/states/Karnataka").status_code == 200
    assert client.get("/api/stats").get_json()["kaggle_india_govt_schools"]["total_states"] == 36
    assert client.get("/api/kaggle-qa?limit=5").get_json()["count"] == 5


def test_registration_teacher_upload_and_admin_ui(client):
    # Register new student
    reg = client.post(
        "/register",
        data={
            "name": "Test Student",
            "email": "test_student_new@govschool.edu.in",
            "password": "password123",
            "role": "student",
            "preferred_language": "Tamil",
            "state_name": "Tamil Nadu",
            "grade_level": "Class 8",
            "school_name": "Govt High School Chennai",
        },
        follow_redirects=True,
    )
    assert reg.status_code == 200
    assert "Registration successful" in reg.get_data(as_text=True)

    # Clean up test student
    with get_db() as con:
        con.execute("DELETE FROM users WHERE email = 'test_student_new@govschool.edu.in'")

    # Teacher login & upload page + book form submit
    _login(client, "teacher@govschool.edu.in", "teacher123")
    assert client.get("/teacher/upload").status_code == 200
    # Teacher must be blocked from Admin-only dashboard
    assert client.get("/admin").status_code == 302

    up = client.post(
        "/teacher/upload",
        data={
            "upload_kind": "book",
            "title": "UI Upload Test Govt Book",
            "author": "Govt Teacher",
            "resource_type": "Teacher Notes",
            "language": "Kannada",
            "state_name": "Karnataka",
            "board": "DSERT / KTBS Karnataka",
            "grade": "Class 8",
            "subject": "Science",
            "keywords": "test, kannada",
            "description": "Test description",
            "content_text": "Test content for reader.",
        },
        follow_redirects=True,
    )
    assert up.status_code == 200
    assert "UI Upload Test Govt Book" in up.get_data(as_text=True)

    # Admin login & delete via UI route
    client.post("/login/admin", data={"email": "admin@govschool.edu.in", "password": "admin123"}, follow_redirects=True)
    with get_db() as con:
        row = con.execute("SELECT id FROM books WHERE title = 'UI Upload Test Govt Book'").fetchone()
    assert row is not None
    del_res = client.post(f"/admin/books/{row['id']}/delete", follow_redirects=True)
    assert del_res.status_code == 200


def test_about_search_streams_translator_and_admin_monitor(client):
    assert (ROOT_DIR / ".env").exists()
    assert (ROOT_DIR / ".env.example").exists()
    assert client.get("/about").status_code == 200
    search_res = client.get("/search?q=Social+Science")
    assert search_res.status_code == 200
    assert "Social Science" in search_res.get_data(as_text=True)

    # 3 Custom login portals
    assert client.get("/login/student").status_code == 200
    assert client.get("/login/teacher").status_code == 200
    assert client.get("/login/admin").status_code == 200

    # Class 12 3 Streams (Science, Commerce, Arts) + full_pdf_url
    for stream, subj in [
        ("Science Stream", "Physics"),
        ("Commerce Stream", "Accountancy & Commerce"),
        ("Arts & Humanities Stream", "History"),
    ]:
        r = client.get(f"/syllabus?grade=Class+12&stream={stream.replace(' ', '+').replace('&', '%26')}&subject={subj.replace(' ', '+').replace('&', '%26')}")
        assert r.status_code == 200
        assert "Full Official Textbook PDF" in r.get_data(as_text=True)

    # Language converter (English -> Kannada & Hindi)
    tr_kn = client.post("/api/translate", json={"text": "Democracy and Constitution", "target_language": "Kannada", "subject": "Social Science", "grade": "Class 10"})
    assert tr_kn.status_code == 200
    assert "ಸಮಾಜ ವಿಜ್ಞಾನ" in tr_kn.get_json()["translated_text"]

    # Admin monitor, add syllabus & broadcast notification
    client.post("/login/admin", data={"email": "admin@govschool.edu.in", "password": "admin123"}, follow_redirects=True)
    adm = client.get("/admin")
    assert adm.status_code == 200
    adm_html = adm.get_data(as_text=True)
    assert "Students Registered" in adm_html
    assert "Teachers" in adm_html

    add_notif = client.post("/admin/notifications/add", data={"title": "Test Notice", "message": "Exam update", "target_role": "all", "state_scope": "Karnataka"}, follow_redirects=True)
    assert add_notif.status_code == 200
    assert "Test Notice" in add_notif.get_data(as_text=True)
    with get_db() as con:
        con.execute("DELETE FROM notifications WHERE title = 'Test Notice'")


def test_4page_about_student_hub_and_flashcards(client):
    home_html = client.get("/").get_data(as_text=True)
    assert "About Digital Library" in home_html
    assert "Complete Platform Navigation" in home_html

    about_html = client.get("/about").get_data(as_text=True)
    for page_label in ("Page 1 of 4", "Page 2 of 4", "Page 3 of 4", "Page 4 of 4"):
        assert page_label in about_html

    fc = client.get("/flashcards?grade=Class+8&subject=Science")
    assert fc.status_code == 200
    assert "Smart Exam Flashcards" in fc.get_data(as_text=True)

    # Student Learning Hub: mark chapter completed + save personal note
    _login(client, "student@govschool.edu.in", "student123")
    ch_id = client.get("/api/syllabus/units?state=Karnataka&grade=Class+6&subject=Science").get_json()["units"][0]["chapters"][0]["id"]
    assert client.post(f"/syllabus/chapter/{ch_id}/complete", follow_redirects=True).status_code == 200
    assert client.post(f"/syllabus/chapter/{ch_id}/note", data={"note_text": "Remember photosynthesis formula"}, follow_redirects=True).status_code == 200
    hub = client.get("/student/hub")
    assert hub.status_code == 200
    assert "Remember photosynthesis formula" in hub.get_data(as_text=True)
    # Clean up test note/progress
    with get_db() as con:
        con.execute("DELETE FROM student_notes WHERE note_text = 'Remember photosynthesis formula'")
        con.execute("DELETE FROM reading_progress WHERE chapter_id = ?", (ch_id,))


def test_class6_to_12_subject_wise_syllabus_papers_and_chatbot(client):
    # Check Karnataka Class 6 Science shows Science units/chapters (not Computer/Social)
    sci = client.get("/syllabus?state=Karnataka&grade=Class+6&subject=Science")
    assert sci.status_code == 200
    sci_html = sci.get_data(as_text=True)
    assert "Food: Where Does It Come From?" in sci_html

    # Check Karnataka Class 6 Kannada shows DSERT Kannada chapters
    kan = client.get("/syllabus?state=Karnataka&grade=Class+6&subject=Kannada")
    assert kan.status_code == 200
    assert "Siri Kannada" in kan.get_data(as_text=True)

    # Check Class 12 Physics
    phy = client.get("/api/syllabus/units?state=Karnataka&grade=Class+12&subject=Physics")
    assert phy.status_code == 200
    phy_data = phy.get_json()
    assert phy_data["count"] >= 1
    ch_id = phy_data["units"][0]["chapters"][0]["id"]

    # Chapter detail + Chapter PDF + Subject Syllabus PDF
    assert client.get(f"/syllabus/chapter/{ch_id}").status_code == 200
    ch_pdf = client.get(f"/api/chapters/{ch_id}/download")
    assert ch_pdf.status_code == 200 and ch_pdf.data.startswith(b"%PDF")

    subj_pdf = client.get("/api/syllabus/download?state=Karnataka&grade=Class+6&subject=Science")
    assert subj_pdf.status_code == 200 and subj_pdf.data.startswith(b"%PDF")

    # Previous papers page + API + PDF download
    assert client.get("/papers").status_code == 200
    papers = client.get("/api/papers").get_json()["papers"]
    assert len(papers) >= 5
    p_pdf = client.get(f"/api/papers/{papers[0]['id']}/download")
    assert p_pdf.status_code == 200 and p_pdf.data.startswith(b"%PDF")

    # Chatbot page + local syllabus tutor + config endpoint
    assert client.get("/chatbot").status_code == 200
    chat_res = client.post(
        "/api/chat",
        json={"message": "Explain Rational Numbers", "grade": "Class 8", "subject": "Mathematics", "state_name": "Karnataka", "language": "English"},
    )
    assert chat_res.status_code == 200
    assert len(chat_res.get_json()["reply"]) > 20


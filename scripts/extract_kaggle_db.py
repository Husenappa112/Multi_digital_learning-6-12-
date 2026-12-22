"""Database Extraction & Seeding Pipeline for Classes 6-10 (5 Languages, 5 States, Uploaded Dataset PDFs)."""

import csv
import json
import sys
from pathlib import Path

from werkzeug.security import generate_password_hash

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from database import DB_PATH, get_db, init_db
from i18n import ALLOWED_STATES, LANGUAGES
from scripts.class6_12_etl import load_dataset_only_syllabus
from scripts.syllabus_seed_data import QUIZZES_SEED, STATE_BOARD_MAP, VIDEOS_SEED

KAGGLE_RAW_DIR = ROOT_DIR / "data" / "kaggle_raw"


def _to_int(val: str) -> int:
    try:
        return int(float(str(val).replace(",", "").strip()))
    except (TypeError, ValueError):
        return 0


def _to_float(val: str) -> float:
    try:
        return round(float(str(val).replace(",", "").strip()), 2)
    except (TypeError, ValueError):
        return 0.0


def _read_csv_by_state(filename: str) -> dict[str, dict]:
    path = KAGGLE_RAW_DIR / "indian-states-education-statistics" / filename
    if not path.exists():
        return {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        return {row["State"].strip(): row for row in csv.DictReader(f) if row.get("State")}


def load_selected_states_from_kaggle(con) -> int:
    """Load ONLY the 5 states matching our 5 supported languages & dataset."""
    con.execute("DELETE FROM states_education")
    lib_rows = _read_csv_by_state("library-facility.csv")
    comp_rows = _read_csv_by_state("computer-availability.csv")
    net_rows = _read_csv_by_state("internet-facility.csv")
    enrol_rows = _read_csv_by_state("student-enrollment.csv")
    teacher_rows = _read_csv_by_state("number-of-teachers.csv")

    inserted = 0
    for state in ALLOWED_STATES:
        board_code, board_name, primary_lang, langs, overview = STATE_BOARD_MAP[state]
        lib = lib_rows.get(state, {})
        comp = comp_rows.get(state, {})
        net = net_rows.get(state, {})
        enr = enrol_rows.get(state, {})
        tch = teacher_rows.get(state, {})

        con.execute(
            """
            INSERT OR REPLACE INTO states_education (
                state_name, board_code, board_name, primary_language, supported_languages,
                govt_schools_total, govt_schools_with_library, govt_library_pct,
                govt_schools_with_computer, govt_computer_pct,
                govt_schools_with_internet, govt_internet_pct,
                total_enrollment, total_teachers, syllabus_overview, kaggle_source
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                state,
                board_code,
                board_name,
                primary_lang,
                json.dumps(langs),
                _to_int(lib.get("Total Schools - Govt.", 0)),
                _to_int(lib.get("Schools with Library Facility - Govt.", 0)),
                _to_float(lib.get("% of Schools with Library Facility - Govt.", 0)),
                _to_int(comp.get("Schools with Computer Facility - Govt.", 0)),
                _to_float(comp.get("% of Schools with Computer Facility - Govt.", 0)),
                _to_int(net.get("Schools with Internet Facility Available - Govt.", 0)),
                _to_float(net.get("% of Schools with Internet Facility available - Govt.", 0)),
                _to_int(enr.get("Enrolment - All Types of Management - Total (Pre-primary to 12)", 0)),
                _to_int(tch.get("Number of Teachers by Gender and Classes Taught - All Types of Management - Total - Total", 0)),
                overview,
                "Kaggle: jiteshkumarsahoo/indian-states-education-statistics",
            ),
        )
        inserted += 1
    return inserted


def seed_database(download_if_missing: bool = False, reset: bool = False) -> dict:
    """Seed strictly 5 languages, 5 states, Classes 6-10, dataset shivu PDFs, and 3 exact Admins."""
    if reset and DB_PATH.exists():
        DB_PATH.unlink()

    init_db()

    with get_db() as con:
        con.execute("DELETE FROM languages")
        for lang in LANGUAGES:
            con.execute(
                "INSERT INTO languages (code, name, native_name, script_name, direction, primary_states) VALUES (?, ?, ?, ?, ?, ?)",
                (lang["code"], lang["name"], lang["native_name"], lang["script_name"], lang["direction"], lang["primary_states"]),
            )

        states_count = load_selected_states_from_kaggle(con)
        load_dataset_only_syllabus(con)

        # Videos & Quizzes (Classes 6-10, 5 languages only)
        con.execute("DELETE FROM videos")
        for v in VIDEOS_SEED:
            if v["grade"] in {"Class 6", "Class 7", "Class 8", "Class 9", "Class 10"} and v["language"] in {"English", "Kannada", "Hindi", "Telugu", "Tamil"}:
                con.execute(
                    """
                    INSERT INTO videos (
                        title, instructor, language, language_code, state_name, board,
                        grade, subject, duration_minutes, keywords, description, video_url,
                        lesson_slides_json, uploaded_by
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        v["title"], v["instructor"], v["language"], v["language_code"],
                        v["state_name"], v["board"], v["grade"], v["subject"],
                        v["duration_minutes"], v["keywords"], v["description"],
                        v["video_url"], json.dumps(v["lesson_slides"], ensure_ascii=False),
                        v["instructor"],
                    ),
                )

        con.execute("DELETE FROM quiz_questions")
        con.execute("DELETE FROM quizzes")
        for qz in QUIZZES_SEED:
            if qz["grade"] in {"Class 6", "Class 7", "Class 8", "Class 9", "Class 10"} and qz["language"] in {"English", "Kannada", "Hindi", "Telugu", "Tamil"}:
                cur = con.execute(
                    """
                    INSERT INTO quizzes (
                        title, language, language_code, state_name, board, grade,
                        subject, description, source_dataset
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        qz["title"], qz["language"], qz["language_code"],
                        qz["state_name"], qz["board"], qz["grade"],
                        qz["subject"], qz["description"], qz["source_dataset"],
                    ),
                )
                quiz_id = cur.lastrowid
                for q_text, a, b, c, d, ans, exp in qz["questions"]:
                    con.execute(
                        """
                        INSERT INTO quiz_questions (
                            quiz_id, question_text, option_a, option_b, option_c,
                            option_d, correct_option, explanation
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (quiz_id, q_text, a, b, c, d, ans, exp),
                    )

        # Clear unused Kaggle QA / chat history to avoid synthetic items
        con.execute("DELETE FROM kaggle_curriculum_qa")
        con.execute("DELETE FROM chat_history")

        # Seed ONLY the 3 authorized Admins + 1 demo Student + 1 demo Teacher
        demo_users = [
            ("Shivakumar", "shivakumar.crb446@gmail.com", "Shivu@8050", "admin", "Kannada", "Karnataka", "Class 10", "Platform Administrator"),
            ("Hemanth", "hemanthn6443@gmail.com", "Hemanth@123", "admin", "English", "Karnataka", "Class 10", "Platform Administrator"),
            ("Kishore", "kishormirjkar027@gmail.com", "Kishore@123", "admin", "English", "Karnataka", "Class 10", "Platform Administrator"),
            ("Aarav Gowda", "student@govschool.edu.in", "student123", "student", "Kannada", "Karnataka", "Class 10", "Govt High School, Mysuru"),
            ("Meenakshi Devi", "teacher@govschool.edu.in", "teacher123", "teacher", "Hindi", "Delhi", "Class 8", "Govt Model School"),
        ]
        for name, email, pwd, role, pref_lang, state, grade, school in demo_users:
            con.execute(
                """
                INSERT OR IGNORE INTO users (
                    name, email, password, role, preferred_language, state_name, grade_level, school_name
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (name, email, generate_password_hash(pwd), role, pref_lang, state, grade, school),
            )

        summary = {
            "states": states_count,
            "languages": con.execute("SELECT COUNT(*) FROM languages").fetchone()[0],
            "books": con.execute("SELECT COUNT(*) FROM books").fetchone()[0],
            "videos": con.execute("SELECT COUNT(*) FROM videos").fetchone()[0],
            "quizzes": con.execute("SELECT COUNT(*) FROM quizzes").fetchone()[0],
            "syllabus_units": con.execute("SELECT COUNT(*) FROM syllabus_units").fetchone()[0],
            "syllabus_chapters": con.execute("SELECT COUNT(*) FROM syllabus_chapters").fetchone()[0],
            "previous_papers": con.execute("SELECT COUNT(*) FROM previous_papers").fetchone()[0],
            "users": con.execute("SELECT COUNT(*) FROM users").fetchone()[0],
        }
    return summary


if __name__ == "__main__":
    reset_flag = "--reset" in sys.argv
    stats = seed_database(download_if_missing=False, reset=reset_flag)
    print("Database seeded successfully:", json.dumps(stats, indent=2))

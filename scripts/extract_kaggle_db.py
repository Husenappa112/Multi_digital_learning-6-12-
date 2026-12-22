"""Kaggle Data Extraction & Multilingual Government Syllabus Seeding Pipeline.

Extracts state-wise Indian government school infrastructure statistics and NCERT
curriculum Q&A datasets from Kaggle into SQLite (library.db), alongside 12-language
government syllabus e-books, interactive video lessons, and quizzes.
"""

import csv
import io
import json
import os
import sys
import urllib.request
import zipfile
from pathlib import Path

from werkzeug.security import generate_password_hash

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from database import DB_PATH, get_db, init_db
from i18n import LANGUAGES
from scripts.class6_12_etl import load_class6_12_syllabus
from scripts.syllabus_seed_data import BOOKS_SEED, QUIZZES_SEED, STATE_BOARD_MAP, VIDEOS_SEED

KAGGLE_RAW_DIR = ROOT_DIR / "data" / "kaggle_raw"

KAGGLE_DATASETS = [
    "jiteshkumarsahoo/indian-states-education-statistics",
    "dhananjayyyyyy/shikshaedge-ncert-curriculum-dataset",
    "aadityas33011/ncert-qa-dataset",
    "aditya22102001/ncert-instructions-dataset",
    "shrutibaghel19/environmental-studies-qa-dataset-ncert-class-v",
]


def download_kaggle_datasets(force: bool = False) -> None:
    """Download public Kaggle datasets into data/kaggle_raw/ if not already cached."""
    KAGGLE_RAW_DIR.mkdir(parents=True, exist_ok=True)
    for ds in KAGGLE_DATASETS:
        slug = ds.split("/")[-1]
        target = KAGGLE_RAW_DIR / slug
        if target.exists() and any(target.iterdir()) and not force:
            continue
        target.mkdir(parents=True, exist_ok=True)
        url = f"https://www.kaggle.com/api/v1/datasets/download/{ds}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        print(f"Downloading Kaggle dataset: {ds} ...")
        with urllib.request.urlopen(req, timeout=45) as resp:
            zbytes = resp.read()
        with zipfile.ZipFile(io.BytesIO(zbytes)) as zf:
            zf.extractall(target)
        print(f"  Extracted {len(zf.namelist())} files to {target}")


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


def load_states_from_kaggle(con) -> int:
    """Load all 36 Indian States/UTs from Kaggle stats and attach State Board syllabus data."""
    lib_rows = _read_csv_by_state("library-facility.csv")
    comp_rows = _read_csv_by_state("computer-availability.csv")
    net_rows = _read_csv_by_state("internet-facility.csv")
    enrol_rows = _read_csv_by_state("student-enrollment.csv")
    teacher_rows = _read_csv_by_state("number-of-teachers.csv")

    all_states = sorted(set(STATE_BOARD_MAP.keys()) | set(lib_rows.keys()))
    inserted = 0
    for state in all_states:
        board_code, board_name, primary_lang, langs, overview = STATE_BOARD_MAP.get(
            state,
            ("NCERT-STATE", f"SCERT {state} / NCERT", "English", ["en", "hi"], "State government school syllabus aligned with NCERT."),
        )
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


def _is_clean_educational_text(text: str) -> bool:
    noise_markers = (
        "ISBN", "ALL RIGHTS RESERVED", "Publication Division", "Bus Stop",
        "Panihati", "Aurobindo Marg", "Reprint Edition", "Chaitra", "Phone :",
        "सिविल लाइंस", "हॉयर सेकेंडरी स्कूल", "editorial", "Chief Editor",
    )
    if not text or len(text.strip()) < 20:
        return False
    return not any(marker.lower() in text.lower() for marker in noise_markers)


def extract_kaggle_qa(con) -> dict[str, list[dict]]:
    """Extract clean NCERT curriculum Q&A items from Kaggle JSON/JSONL files."""
    extracted: dict[str, list[dict]] = {"hindi_science": [], "english_math": [], "english_lit": [], "english_evs": []}

    # 1. ShikshaEdge Hindi NCERT Curriculum
    hindi_path = KAGGLE_RAW_DIR / "shikshaedge-ncert-curriculum-dataset" / "curriculum_dataset.jsonl"
    if hindi_path.exists():
        with hindi_path.open(encoding="utf-8") as f:
            for line in f:
                if len(extracted["hindi_science"]) >= 80:
                    break
                row = json.loads(line)
                instr = row.get("instruction", "").strip()
                resp = row.get("response", "").strip()
                if _is_clean_educational_text(resp) and len(resp) > 40:
                    extracted["hindi_science"].append(
                        {"question": instr[:240], "context": "", "answer": resp[:600]}
                    )
                    con.execute(
                        "INSERT INTO kaggle_curriculum_qa (dataset_slug, language, grade, subject, question, context, answer) VALUES (?, ?, ?, ?, ?, ?, ?)",
                        ("dhananjayyyyyy/shikshaedge-ncert-curriculum-dataset", "Hindi", "Class 8", "Science", instr[:240], "", resp[:600]),
                    )

    # 2. NCERT QA Dataset (Math & Science)
    qa_path = KAGGLE_RAW_DIR / "ncert-qa-dataset" / "train.jsonl"
    if qa_path.exists():
        with qa_path.open(encoding="utf-8") as f:
            for line in f:
                if len(extracted["english_math"]) >= 80:
                    break
                row = json.loads(line)
                q = row.get("instruction", "").strip()
                a = row.get("output", "").strip()
                if len(q) > 15 and len(a) > 10 and "drawing lines" not in q.lower():
                    extracted["english_math"].append({"question": q[:240], "context": row.get("context", "")[:300], "answer": a[:500]})
                    con.execute(
                        "INSERT INTO kaggle_curriculum_qa (dataset_slug, language, grade, subject, question, context, answer) VALUES (?, ?, ?, ?, ?, ?, ?)",
                        ("aadityas33011/ncert-qa-dataset", "English", "Class 7", "Mathematics", q[:240], row.get("context", "")[:300], a[:500]),
                    )

    # 3. NCERT Instructions Dataset
    inst_path = KAGGLE_RAW_DIR / "ncert-instructions-dataset" / "merged_qa.jsonl"
    if inst_path.exists():
        with inst_path.open(encoding="utf-8") as f:
            for line in f:
                if len(extracted["english_lit"]) >= 80:
                    break
                row = json.loads(line)
                q = row.get("instruction", "").strip()
                ctx = row.get("input", "").strip()
                a = row.get("output", "").strip()
                if _is_clean_educational_text(q) and _is_clean_educational_text(a):
                    extracted["english_lit"].append({"question": q[:240], "context": ctx[:300], "answer": a[:500]})
                    con.execute(
                        "INSERT INTO kaggle_curriculum_qa (dataset_slug, language, grade, subject, question, context, answer) VALUES (?, ?, ?, ?, ?, ?, ?)",
                        ("aditya22102001/ncert-instructions-dataset", "English", "Class 11", "Language & Literature", q[:240], ctx[:300], a[:500]),
                    )

    # 4. NCERT Class V EVS QA Dataset
    evs_path = KAGGLE_RAW_DIR / "environmental-studies-qa-dataset-ncert-class-v" / "qa_dataset.json"
    if evs_path.exists():
        with evs_path.open(encoding="utf-8") as f:
            items = json.load(f)
        for item in items:
            if len(extracted["english_evs"]) >= 60:
                break
            passage = item.get("passage", "").strip()
            if not _is_clean_educational_text(passage):
                continue
            for pair in item.get("qa_pairs", [])[:2]:
                q = pair.get("question", "").strip()
                a = pair.get("answer", "").strip()
                if _is_clean_educational_text(q) and len(a) >= 3:
                    extracted["english_evs"].append({"question": q[:220], "context": passage[:240], "answer": a[:300]})
                    con.execute(
                        "INSERT INTO kaggle_curriculum_qa (dataset_slug, language, grade, subject, question, context, answer) VALUES (?, ?, ?, ?, ?, ?, ?)",
                        ("shrutibaghel19/environmental-studies-qa-dataset-ncert-class-v", "English", "Class 5", "Environmental Studies (EVS)", q[:220], passage[:240], a[:300]),
                    )
    return extracted


def seed_database(download_if_missing: bool = True, reset: bool = False) -> dict:
    """Run full ETL + 12-language government syllabus seeding into SQLite."""
    if download_if_missing:
        try:
            download_kaggle_datasets(force=False)
        except Exception as exc:
            print(f"Warning: Kaggle download skipped/offline ({exc}). Using local cache if available.")

    if reset and DB_PATH.exists():
        DB_PATH.unlink()

    init_db()

    with get_db() as con:
        # Languages (12 Indian Govt School Languages)
        for lang in LANGUAGES:
            con.execute(
                "INSERT OR REPLACE INTO languages (code, name, native_name, script_name, direction, primary_states) VALUES (?, ?, ?, ?, ?, ?)",
                (lang["code"], lang["name"], lang["native_name"], lang["script_name"], lang["direction"], lang["primary_states"]),
            )

        # States & UTs from Kaggle
        states_count = load_states_from_kaggle(con)

        # Only populate books/videos/quizzes/users if empty (or reset)
        existing_books = con.execute("SELECT COUNT(*) FROM books").fetchone()[0]
        if existing_books == 0:
            con.execute("DELETE FROM kaggle_curriculum_qa")
            qa_extracted = extract_kaggle_qa(con)

            # Seed curated 12-language books
            for b in BOOKS_SEED:
                con.execute(
                    """
                    INSERT INTO books (
                        title, author, language, language_code, state_name, board, grade,
                        subject, resource_type, keywords, description, content_text,
                        uploaded_by, is_govt_syllabus, source_dataset
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
                    """,
                    (
                        b["title"], b["author"], b["language"], b["language_code"],
                        b["state_name"], b["board"], b["grade"], b["subject"],
                        b["resource_type"], b["keywords"], b["description"],
                        b["content_text"], b["author"], b["source_dataset"],
                    ),
                )

            # Add Kaggle-derived NCERT Study Compendium E-Books directly from extracted rows
            if qa_extracted["hindi_science"]:
                snippets = "\n\n".join(
                    f"• {row['answer']}" for row in qa_extracted["hindi_science"][:8]
                )
                con.execute(
                    """
                    INSERT INTO books (
                        title, author, language, language_code, state_name, board, grade,
                        subject, resource_type, keywords, description, content_text,
                        uploaded_by, is_govt_syllabus, source_dataset
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
                    """,
                    (
                        "NCERT विज्ञान संकलन — Kaggle Curriculum Extracts (Hindi)",
                        "NCERT / Kaggle ShikshaEdge Dataset",
                        "Hindi", "hi", "Madhya Pradesh",
                        "MPBSE / SCERT Madhya Pradesh", "Class 8", "Science",
                        "Study Guide", "hindi, ncert, kaggle, science, revision",
                        "Revision study pack extracted directly from the Kaggle ShikshaEdge NCERT Hindi Science curriculum dataset.",
                        f"Kaggle NCERT Hindi Science Key Extracts:\n\n{snippets}",
                        "Kaggle ETL Pipeline",
                        "Kaggle: dhananjayyyyyy/shikshaedge-ncert-curriculum-dataset",
                    ),
                )

            if qa_extracted["english_math"]:
                math_snippets = "\n\n".join(
                    f"Q: {row['question']}\nAns: {row['answer']}" for row in qa_extracted["english_math"][:8]
                )
                con.execute(
                    """
                    INSERT INTO books (
                        title, author, language, language_code, state_name, board, grade,
                        subject, resource_type, keywords, description, content_text,
                        uploaded_by, is_govt_syllabus, source_dataset
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
                    """,
                    (
                        "NCERT Mathematics Practice & Solved Examples (Kaggle Extract)",
                        "NCERT / Kaggle QA Dataset",
                        "English", "en", "Delhi",
                        "NCERT (Central / KVS / JNV)", "Class 7", "Mathematics",
                        "Study Guide", "english, maths, ncert, kaggle, integers, symmetry, fractions",
                        "Solved NCERT Mathematics Q&A extracted directly from the Kaggle ncert-qa-dataset for government school practice.",
                        f"Extracted NCERT Mathematics Practice Problems:\n\n{math_snippets}",
                        "Kaggle ETL Pipeline",
                        "Kaggle: aadityas33011/ncert-qa-dataset",
                    ),
                )

            if qa_extracted["english_lit"]:
                lit_snippets = "\n\n".join(
                    f"Q: {row['question']}\nA: {row['answer']}" for row in qa_extracted["english_lit"][:8]
                )
                con.execute(
                    """
                    INSERT INTO books (
                        title, author, language, language_code, state_name, board, grade,
                        subject, resource_type, keywords, description, content_text,
                        uploaded_by, is_govt_syllabus, source_dataset
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
                    """,
                    (
                        "NCERT Hornbill & History Reading Comprehension (Kaggle Extract)",
                        "NCERT / Kaggle Instructions Dataset",
                        "English", "en", "Chandigarh",
                        "NCERT (Central / KVS / JNV)", "Class 11", "English",
                        "Study Guide", "english, hornbill, literature, tutankhamun, reading, ncert",
                        "Chapter comprehension questions and answers extracted from Kaggle ncert-instructions-dataset.",
                        f"NCERT Class 11 Reading & Comprehension Bank:\n\n{lit_snippets}",
                        "Kaggle ETL Pipeline",
                        "Kaggle: aditya22102001/ncert-instructions-dataset",
                    ),
                )

            # Seed Videos
            for v in VIDEOS_SEED:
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

            # Seed Quizzes & Questions
            for qz in QUIZZES_SEED:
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

            # Seed 3 exact Admin accounts + Student & Teacher accounts
            demo_users = [
                ("Shivakumar", "shivakumar.crb446@gmail.com", "Shivu@8050", "admin", "Kannada", "Karnataka", "Class 10", "Platform Administrator"),
                ("Hemanth", "hemanthn6443@gmail.com", "Hemanth@123", "admin", "English", "Karnataka", "Class 10", "Platform Administrator"),
                ("Kishore", "kishormirjkar027@gmail.com", "Kishore@123", "admin", "English", "Karnataka", "Class 10", "Platform Administrator"),
                ("Aarav Gowda", "student@govschool.edu.in", "student123", "student", "Kannada", "Karnataka", "Class 8", "Govt High School, Mysuru"),
                ("Meenakshi Devi", "teacher@govschool.edu.in", "teacher123", "teacher", "Hindi", "Uttar Pradesh", "Class 8", "Govt Model Inter College, Lucknow"),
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

            # Seed Class 6-12 Unit/Chapter Syllabus & Previous Papers
            syllabus_stats = load_class6_12_syllabus(con)

        summary = {
            "states": states_count,
            "languages": con.execute("SELECT COUNT(*) FROM languages").fetchone()[0],
            "books": con.execute("SELECT COUNT(*) FROM books").fetchone()[0],
            "videos": con.execute("SELECT COUNT(*) FROM videos").fetchone()[0],
            "quizzes": con.execute("SELECT COUNT(*) FROM quizzes").fetchone()[0],
            "kaggle_qa": con.execute("SELECT COUNT(*) FROM kaggle_curriculum_qa").fetchone()[0],
            "syllabus_units": con.execute("SELECT COUNT(*) FROM syllabus_units").fetchone()[0],
            "syllabus_chapters": con.execute("SELECT COUNT(*) FROM syllabus_chapters").fetchone()[0],
            "previous_papers": con.execute("SELECT COUNT(*) FROM previous_papers").fetchone()[0],
            "users": con.execute("SELECT COUNT(*) FROM users").fetchone()[0],
        }
    return summary


if __name__ == "__main__":
    reset_flag = "--reset" in sys.argv
    stats = seed_database(download_if_missing=True, reset=reset_flag)
    print("Database seeded successfully:", json.dumps(stats, indent=2))

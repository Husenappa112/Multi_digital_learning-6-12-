import os
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get("LIBRARY_DB_PATH", BASE_DIR / "library.db"))
UPLOAD_DIR = BASE_DIR / "static" / "uploads"


def get_db() -> sqlite3.Connection:
    """Return a SQLite connection with row access by column name and foreign keys enabled."""
    con = sqlite3.connect(DB_PATH, timeout=15.0)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def init_db() -> None:
    """Create all database tables and indexes if they do not already exist."""
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    with get_db() as con:
        con.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'student' CHECK (role IN ('student', 'teacher', 'admin')),
                preferred_language TEXT NOT NULL DEFAULT 'English',
                state_name TEXT NOT NULL DEFAULT 'Karnataka',
                grade_level TEXT NOT NULL DEFAULT 'Class 8',
                school_name TEXT NOT NULL DEFAULT 'Government High School',
                is_logged_in INTEGER NOT NULL DEFAULT 0,
                last_login TIMESTAMP,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS languages (
                code TEXT PRIMARY KEY,
                name TEXT UNIQUE NOT NULL,
                native_name TEXT NOT NULL,
                script_name TEXT NOT NULL,
                direction TEXT NOT NULL DEFAULT 'ltr',
                primary_states TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS states_education (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                state_name TEXT UNIQUE NOT NULL,
                board_code TEXT NOT NULL,
                board_name TEXT NOT NULL,
                primary_language TEXT NOT NULL,
                supported_languages TEXT NOT NULL,
                govt_schools_total INTEGER DEFAULT 0,
                govt_schools_with_library INTEGER DEFAULT 0,
                govt_library_pct REAL DEFAULT 0.0,
                govt_schools_with_computer INTEGER DEFAULT 0,
                govt_computer_pct REAL DEFAULT 0.0,
                govt_schools_with_internet INTEGER DEFAULT 0,
                govt_internet_pct REAL DEFAULT 0.0,
                total_enrollment INTEGER DEFAULT 0,
                total_teachers INTEGER DEFAULT 0,
                syllabus_overview TEXT NOT NULL,
                kaggle_source TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                language TEXT NOT NULL,
                language_code TEXT NOT NULL,
                state_name TEXT NOT NULL,
                board TEXT NOT NULL,
                grade TEXT NOT NULL,
                subject TEXT NOT NULL,
                stream TEXT NOT NULL DEFAULT 'General (Class 6-10)',
                resource_type TEXT NOT NULL DEFAULT 'Textbook',
                keywords TEXT NOT NULL DEFAULT '',
                description TEXT NOT NULL,
                content_text TEXT NOT NULL,
                file_path TEXT,
                full_pdf_url TEXT DEFAULT '',
                uploaded_by TEXT NOT NULL DEFAULT 'State Syllabus Board',
                is_govt_syllabus INTEGER NOT NULL DEFAULT 1,
                source_dataset TEXT NOT NULL DEFAULT 'Government Syllabus Repository',
                downloads_count INTEGER NOT NULL DEFAULT 0,
                views_count INTEGER NOT NULL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS videos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                instructor TEXT NOT NULL,
                language TEXT NOT NULL,
                language_code TEXT NOT NULL,
                state_name TEXT NOT NULL,
                board TEXT NOT NULL,
                grade TEXT NOT NULL,
                subject TEXT NOT NULL,
                duration_minutes INTEGER NOT NULL DEFAULT 12,
                keywords TEXT NOT NULL DEFAULT '',
                description TEXT NOT NULL,
                video_url TEXT,
                lesson_slides_json TEXT NOT NULL,
                uploaded_by TEXT NOT NULL DEFAULT 'DIKSHA / State e-Vidya',
                views_count INTEGER NOT NULL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS quizzes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                language TEXT NOT NULL,
                language_code TEXT NOT NULL,
                state_name TEXT NOT NULL,
                board TEXT NOT NULL,
                grade TEXT NOT NULL,
                subject TEXT NOT NULL,
                description TEXT NOT NULL,
                source_dataset TEXT NOT NULL DEFAULT 'NCERT / SCERT Question Bank',
                created_by TEXT NOT NULL DEFAULT 'Syllabus Assessment Cell',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS quiz_questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                quiz_id INTEGER NOT NULL,
                question_text TEXT NOT NULL,
                option_a TEXT NOT NULL,
                option_b TEXT NOT NULL,
                option_c TEXT NOT NULL,
                option_d TEXT NOT NULL,
                correct_option TEXT NOT NULL,
                explanation TEXT NOT NULL DEFAULT '',
                FOREIGN KEY (quiz_id) REFERENCES quizzes(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS quiz_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                quiz_id INTEGER NOT NULL,
                score INTEGER NOT NULL,
                total_questions INTEGER NOT NULL,
                percentage REAL NOT NULL,
                answers_json TEXT NOT NULL,
                attempted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (quiz_id) REFERENCES quizzes(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS kaggle_curriculum_qa (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dataset_slug TEXT NOT NULL,
                language TEXT NOT NULL,
                grade TEXT NOT NULL,
                subject TEXT NOT NULL,
                question TEXT NOT NULL,
                context TEXT NOT NULL DEFAULT '',
                answer TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS bookmarks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                resource_type TEXT NOT NULL CHECK (resource_type IN ('book', 'video')),
                resource_id INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(user_id, resource_type, resource_id),
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS syllabus_units (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                state_scope TEXT NOT NULL DEFAULT 'All States (NCERT)',
                board TEXT NOT NULL,
                grade TEXT NOT NULL,
                stream TEXT NOT NULL DEFAULT 'General (Class 6-10)',
                subject TEXT NOT NULL,
                unit_number INTEGER NOT NULL DEFAULT 1,
                unit_title TEXT NOT NULL,
                book_title TEXT NOT NULL,
                language TEXT NOT NULL DEFAULT 'English',
                ncert_code TEXT DEFAULT '',
                official_pdf_url TEXT DEFAULT '',
                full_pdf_url TEXT DEFAULT '',
                teacher_thoughts TEXT NOT NULL DEFAULT '',
                exam_advice TEXT NOT NULL DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS syllabus_chapters (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                unit_id INTEGER NOT NULL,
                chapter_number INTEGER NOT NULL DEFAULT 1,
                chapter_title TEXT NOT NULL,
                language TEXT NOT NULL DEFAULT 'English',
                learning_objectives TEXT NOT NULL DEFAULT '',
                key_concepts TEXT NOT NULL DEFAULT '',
                study_notes TEXT NOT NULL DEFAULT '',
                teacher_relation_notes TEXT NOT NULL DEFAULT '',
                practice_questions TEXT NOT NULL DEFAULT '',
                official_chapter_pdf_url TEXT DEFAULT '',
                source_dataset TEXT NOT NULL DEFAULT 'NCERT / State Board Official Syllabus',
                FOREIGN KEY (unit_id) REFERENCES syllabus_units(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS previous_papers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                state_name TEXT NOT NULL,
                board TEXT NOT NULL,
                grade TEXT NOT NULL,
                subject TEXT NOT NULL,
                language TEXT NOT NULL,
                exam_year TEXT NOT NULL,
                paper_type TEXT NOT NULL DEFAULT 'Previous Year Question Paper',
                title TEXT NOT NULL,
                questions_text TEXT NOT NULL,
                marking_scheme TEXT NOT NULL DEFAULT '',
                source TEXT NOT NULL DEFAULT 'State / CBSE Question Bank'
            );

            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_key TEXT NOT NULL,
                user_id INTEGER,
                grade TEXT NOT NULL DEFAULT 'Class 8',
                subject TEXT NOT NULL DEFAULT 'All Subjects',
                state_name TEXT NOT NULL DEFAULT 'Karnataka',
                language TEXT NOT NULL DEFAULT 'English',
                user_message TEXT NOT NULL,
                bot_reply TEXT NOT NULL,
                engine TEXT NOT NULL DEFAULT 'local',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS activity_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                user_name TEXT NOT NULL DEFAULT 'Guest',
                role TEXT NOT NULL DEFAULT 'guest',
                action TEXT NOT NULL,
                details TEXT NOT NULL DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS notifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                message TEXT NOT NULL,
                target_role TEXT NOT NULL DEFAULT 'all',
                state_scope TEXT NOT NULL DEFAULT 'All States',
                created_by TEXT NOT NULL DEFAULT 'Administrator',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS reading_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                chapter_id INTEGER NOT NULL,
                status TEXT NOT NULL DEFAULT 'completed',
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(user_id, chapter_id),
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (chapter_id) REFERENCES syllabus_chapters(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS student_notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                chapter_id INTEGER NOT NULL,
                note_text TEXT NOT NULL,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (chapter_id) REFERENCES syllabus_chapters(id) ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_books_lang_state_grade ON books(language, state_name, grade, subject);
            CREATE INDEX IF NOT EXISTS idx_videos_lang_state_grade ON videos(language, state_name, grade, subject);
            CREATE INDEX IF NOT EXISTS idx_quizzes_lang_state_grade ON quizzes(language, state_name, grade, subject);
            CREATE INDEX IF NOT EXISTS idx_kaggle_qa_lang ON kaggle_curriculum_qa(language, subject);
            CREATE INDEX IF NOT EXISTS idx_units_grade_subj ON syllabus_units(grade, subject, state_scope);
            CREATE INDEX IF NOT EXISTS idx_chapters_unit ON syllabus_chapters(unit_id, chapter_number);
            CREATE INDEX IF NOT EXISTS idx_papers_grade_subj ON previous_papers(grade, subject, state_name);
            """
        )

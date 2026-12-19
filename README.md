# Digital Library and Knowledge Sharing Platform for Government Schools (Classes 6–12)

A comprehensive, full-stack **Multilingual Digital Library, Government Syllabus Explorer, Assessment Platform, and Gemini AI Tutor** built specifically for government school students and teachers across **all 36 Indian States & Union Territories**, supporting **12 Indian Languages**, **Classes 6 to 12**, and **3 Senior Secondary Streams (Science, Commerce, Arts & Humanities)**.

---

## Table of Contents
1. [Project Overview & Problem Statements](#1-project-overview--problem-statements)
2. [Key Features & Unique Student Tools](#2-key-features--unique-student-tools)
3. [Multilingual Coverage (12 Indian Languages)](#3-multilingual-coverage-12-indian-languages)
4. [Class 6–12, Stream-Wise & State-Wise Syllabus Architecture](#4-class-612-stream-wise--state-wise-syllabus-architecture)
5. [Kaggle & Official Textbook Data Extraction Pipeline](#5-kaggle--official-textbook-data-extraction-pipeline)
6. [Database Schema Design (SQLite)](#6-database-schema-design-sqlite)
7. [Custom Role Portals & Admin Activity Monitoring](#7-custom-role-portals--admin-activity-monitoring)
8. [Gemini AI Syllabus Tutor & Language Converter](#8-gemini-ai-syllabus-tutor--language-converter)
9. [REST API Reference](#9-rest-api-reference)
10. [Installation, `.env` Configuration & Running Locally](#10-installation-env-configuration--running-locally)
11. [Automated Testing](#11-automated-testing)

---

## 1. Project Overview & Problem Statements

Students studying in Indian government schools often face structural barriers when accessing digital educational content:

1. **Language Barrier:** Quality educational materials are predominantly published in English, making technical concepts difficult for mother-tongue learners.
2. **Lack of Regional Textbooks:** Students struggle to locate State Board textbooks (such as Karnataka DSERT/KTBS, Maharashtra Balbharati, Tamil Nadu Samacheer Kalvi, WBBSE, GCERT, OSEPA, PSEB, JKBOSE) in one unified system.
3. **Limited Digital Learning in Rural Schools:** Kaggle's Indian States Education Statistics show wide disparities in school libraries and internet availability across states—necessitating lightweight offline-friendly PDF and TXT study packs.
4. **Unavailability of Translated Materials:** Students studying Social Science, Science, or Mathematics often need instant conversion between English, Kannada, Hindi, and other regional languages.
5. **Scattered Learning Resources:** Books, video lessons, previous year question papers, flashcards, and quizzes normally live across disconnected websites.
6. **Difficulty Understanding Technical Subjects:** Subjects like Physics, Chemistry, Algebra, and Computer Science require step-by-step teacher guidance, concept relations, and visual walkthroughs.
7. **Limited Regional Video Lessons:** Video lessons are rarely organized by State Board, Class, Subject, and regional language.

### Core Objectives Achieved
- **Centralized Platform** for e-books, full multi-page Part 1/Part 2 textbook PDFs, class-wise/unit-wise/chapter-wise syllabi, videos, previous papers, quizzes, and flashcards.
- **Multilingual Support across 12 Indian Languages** (exceeding the minimum 10-language requirement) with dynamic UI switching and live chapter translation.
- **Verified Government Syllabus Only** — strictly mapped to NCERT, DSERT Karnataka, and State SCERT Boards across Classes 6 to 12.
- **Role-Based Portals** with custom login pages for **Students**, **Teachers**, and **Administrators**, including real-time student/teacher activity monitoring and admin notifications.

---

## 2. Key Features & Unique Student Tools

| Feature | Description | Route |
|---|---|---|
| **Global Search Bar** | Search across Syllabus Chapters, Full PDFs, Previous Papers, Videos, Quizzes & States | `/search` |
| **4-Page About & Resource Guide** | Full documentation of mission, resources, architecture, and roadmap | `/about` |
| **Class 6–12 Syllabus Navigator** | Filter by **State → Class (6–12) → Stream (11–12) → Subject → Unit → Chapter** | `/syllabus` |
| **Full Official Textbook PDFs** | Direct download of 58+ merged multi-hundred-page Part 1 & Part 2 NCERT PDFs + server-side Unicode PDFs | `/library`, `/api/books/<id>/download` |
| **Live Language Converter** | Convert any chapter or book between English, Kannada, Hindi, and all 12 languages | `/api/translate` |
| **Previous Year & Model Papers** | Multi-section 80-mark KSEAB SSLC, CBSE, UPMSP & Maharashtra SSC papers + marking schemes + PDF export | `/papers` |
| **My Student Learning Hub** | Track completed chapters, personal revision notes, saved bookmarks, and quiz score history | `/student/hub` |
| **Smart Exam Flashcards** | Interactive flip-card deck generated from Class 6–12 chapters & Kaggle NCERT Q&A | `/flashcards` |
| **Interactive Video Lessons** | Slide-by-slide blackboard lessons with Web Speech API voice narration in 12 languages + `.mp4` support | `/videos` |
| **Multilingual Quizzes** | Auto-graded MCQ assessments with per-question explanations & saved student history | `/quizzes` |
| **Gemini AI Syllabus Tutor** | Class 6–12 AI tutor grounded in SQLite chapters & Kaggle QA (via `google-genai`) | `/chatbot` |
| **REST API & Live Explorer** | 20+ documented JSON endpoints with interactive browser tester | `/api-docs` |

---

## 3. Multilingual Coverage (12 Indian Languages)

The interface and educational content support **12 Government-recognized Indian Languages**:

| Code | Language | Native Script | Script Family | Primary State Boards |
|---|---|---|---|---|
| `en` | English | English | Latin (LTR) | All India (NCERT / CBSE / State English Medium) |
| `kn` | Kannada | ಕನ್ನಡ | Kannada (LTR) | Karnataka (DSERT / KTBS / KSEAB) |
| `hi` | Hindi | हिन्दी | Devanagari (LTR) | UP, Bihar, Rajasthan, MP, Haryana, HP, UK, JH, CG, Delhi |
| `ta` | Tamil | தமிழ் | Tamil (LTR) | Tamil Nadu, Puducherry (Samacheer Kalvi) |
| `te` | Telugu | తెలుగు | Telugu (LTR) | Andhra Pradesh, Telangana (SCERT AP & TS) |
| `mr` | Marathi | मराठी | Devanagari (LTR) | Maharashtra, Goa (Balbharati / SCERT) |
| `bn` | Bengali | বাংলা | Bengali (LTR) | West Bengal, Tripura (WBBSE / TBSE) |
| `ml` | Malayalam | മലയാളം | Malayalam (LTR) | Kerala, Lakshadweep (SCERT Kerala) |
| `gu` | Gujarati | ગુજરાતી | Gujarati (LTR) | Gujarat, DNH & DD (GCERT / GSEB) |
| `or` | Odia | ଓଡ଼ିଆ | Odia (LTR) | Odisha (OSEPA / BSE Odisha) |
| `pa` | Punjabi | ਪੰਜਾਬੀ | Gurmukhi (LTR) | Punjab, Chandigarh (PSEB / SCERT) |
| `ur` | Urdu | اردو | Perso-Arabic (**RTL**) | Jammu & Kashmir, Telangana, Karnataka, UP, Bihar |

---

## 4. Class 6–12, Stream-Wise & State-Wise Syllabus Architecture

The platform is focused strictly on **Classes 6 through 12** (middle school, secondary/SSLC, and senior secondary/PUC):

### Classes 6 to 10 (State & NCERT Integrated)
For every state (e.g., **Karnataka DSERT/KTBS**), students select their class and subject cleanly:
- **Regional / First Language** (e.g., *Siri Kannada*, *Tili Kannada*, *Balbharati Marathi*, *Samacheer Kalvi Tamil*, etc.)
- **English** (*Poorvi*, *Honeysuckle*, *Honeycomb*, *Honeydew*, *Beehive*, *First Flight*)
- **Hindi** (*Malhar*, *Vasant*, *Durva*, *Kshitij*, *Kritika*, *Sparsh*)
- **Mathematics** (*Ganita Prakash*, *NCERT Mathematics*)
- **Science** (*Curiosity*, *Physics, Chemistry & Biology*)
- **Social Science** (*Part 1 & Part 2*: History, Geography, Political Science/Civics, Economics)
- **Computer Science & ICT** (Hardware, Scratch, HTML, Python, SQL & Cyber Safety)

### Classes 11 & 12 (Three Official Academic Streams)
- **Science Stream:** Physics (Part 1 & 2), Chemistry (Part 1 & 2), Mathematics (Part 1 & 2), Biology, Computer Science (Python & SQL), English, Hindi/Regional Language.
- **Commerce Stream:** Accountancy (Part 1 & 2), Business Studies (Part 1 & 2), Economics (Micro & Macro / Indian Economic Development), Mathematics, Computer Science, English, Hindi.
- **Arts & Humanities Stream:** History (Themes in World/Indian History Parts 1–3), Geography, Political Science, Sociology, Psychology, Economics, Kannada/Hindi/English Literature.

---

## 5. Kaggle & Official Textbook Data Extraction Pipeline

The reproducible ETL pipeline (`scripts/extract_kaggle_db.py` + `scripts/class6_12_etl.py`) extracts and normalizes real datasets from multiple authoritative sources:

1. **Kaggle Datasets (`data/kaggle_raw/`):**
   - `jiteshkumarsahoo/indian-states-education-statistics` — Extracts government school counts, library %, computer %, internet %, student enrollment, and teacher counts across **all 36 Indian States & UTs**.
   - `dhananjayyyyyy/shikshaedge-ncert-curriculum-dataset` — Hindi NCERT Science & curriculum Q&A.
   - `aadityas33011/ncert-qa-dataset` — English NCERT Mathematics & Science Q&A.
   - `aditya22102001/ncert-instructions-dataset` — NCERT Literature & History comprehension Q&A.
   - `shrutibaghel19/environmental-studies-qa-dataset-ncert-class-v` — NCERT environmental science Q&A.
2. **Official NCERT & Merged Full-Book PDF Catalogs (`data/ncert_raw/`):**
   - `manisoni28/books` (`books.json`) — **1,268+ official NCERT chapters** across Classes 6–12.
   - `aayushdutt/ncert-downloader` (`ncert_catalog.json`) — **766 multilingual textbook entries** across Indian languages.
   - `manjunath5496/NCERT-Books` & `avallark/NCERT-TextBooks` — **58+ complete merged multi-hundred-page official Part 1 & Part 2 PDFs**.

To re-extract and rebuild `library.db` from scratch:
```bash
python scripts/extract_kaggle_db.py --reset
```

---

## 6. Database Schema Design (SQLite)

`database.py` creates and indexes 15 normalized relational tables in `library.db`:

- **`users`**: Student, Teacher, and Admin accounts with `role`, `preferred_language`, `state_name`, `grade_level`, `school_name`, `is_logged_in`, and `last_login`.
- **`languages`**: 12 supported Indian languages with script direction (`ltr`/`rtl`).
- **`states_education`**: All 36 Indian States/UTs with Kaggle government-school metrics and official State Board mappings.
- **`syllabus_units`**: State-wise, Class-wise (6–12), Stream-wise, and Subject-wise units with teacher advice, exam strategy, and full PDF URLs.
- **`syllabus_chapters`**: **1,527 chapters** with learning objectives, key concepts, study notes, teacher concept relations, and practice questions.
- **`books`**: **206 e-books & full textbook PDFs** across 12 languages.
- **`previous_papers`**: State Board & CBSE multi-section question papers with valuation marking schemes.
- **`videos`**: Multilingual educational lessons with JSON blackboard slides & uploaded `.mp4`/`.webm` playback.
- **`quizzes`**, **`quiz_questions`**, **`quiz_attempts`**: Auto-graded MCQ assessments and student score logs.
- **`kaggle_curriculum_qa`**: **301** cleaned NCERT curriculum Q&A entries.
- **`bookmarks`**, **`reading_progress`**, **`student_notes`**: Student personal study tracking.
- **`activity_logs`** & **`notifications`**: Real-time audit log and Admin-only broadcast announcements.
- **`chat_history`**: Saved AI Tutor conversations.

---

## 7. Custom Role Portals & Admin Activity Monitoring

| Role | Custom Login URL | Demo Credentials | Permissions |
|---|---|---|---|
| **Student** | `/login/student` | `student@govschool.edu.in` / `student123` | Browse syllabi, convert languages, download full PDFs, track progress, save notes, flashcards, quizzes, AI tutor |
| **Teacher** | `/login/teacher` | `teacher@govschool.edu.in` / `teacher123` | All student tools + upload study materials, video lessons, and quizzes (`/teacher/upload`) |
| **Administrator** | `/login/admin` | `admin@govschool.edu.in` / `admin123` | **Admin-only**: Monitor registered & logged-in students, inspect student & teacher activities, add official syllabi (`/admin/syllabus/add`), publish notifications (`/admin/notifications/add`), full CRUD |

---

## 8. Gemini AI Syllabus Tutor & Language Converter

- Implemented in `chatbot.py` using the official **`google-genai`** Python SDK (`from google import genai; from google.genai import types`, model `gemini-2.5-flash` with `gemini-flash-latest` fallback).
- Grounded via SQLite retrieval (`syllabus_chapters`, `previous_papers`, `kaggle_curriculum_qa`) for Classes 6–12 across all subjects and 12 languages.
- **Zero-crash offline fallback:** Works immediately using the local NCERT/SCERT database even before a Gemini key is entered, and switches to live Gemini AI as soon as `GEMINI_API_KEY` is configured in `.env` or the Chatbot UI.

---

## 9. REST API Reference

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/health` | Service status & database table counts |
| `GET` | `/api/languages` | List all 12 supported Indian languages |
| `GET` | `/api/states` & `/api/states/<name>` | Kaggle state-wise stats & state board details |
| `GET` | `/api/syllabus` | Supported boards, grades (6–12), streams & subjects |
| `GET` | `/api/syllabus/units?state=...&grade=...&stream=...&subject=...` | Class-wise, Stream-wise & Subject-wise units + chapters |
| `GET` | `/api/chapters/<id>/download` | Generate & download chapter study pack PDF |
| `GET` | `/api/syllabus/download?state=...&grade=...&subject=...` | Generate & download complete subject syllabus PDF |
| `GET` | `/api/books`, `POST`, `PUT`, `DELETE` | Search, create (Teacher/Admin, Govt-Board validated), update & delete books |
| `GET` | `/api/books/<id>/download?format=pdf\|txt` | Download generated Unicode PDF or TXT study pack |
| `GET` | `/api/papers` & `/api/papers/<id>/download` | Search & download previous question papers as PDF |
| `GET` | `/api/videos`, `POST`, `DELETE` | Multilingual interactive video lessons |
| `GET` | `/api/quizzes`, `POST /api/quizzes/<id>/submit` | Fetch & auto-grade MCQ quizzes |
| `GET` | `/api/kaggle-qa` | Search extracted Kaggle NCERT Q&A bank |
| `POST` | `/api/translate` | Convert chapter/book content into any of the 12 languages |
| `POST` | `/api/chat`, `POST /api/chat/config`, `GET /api/chat/status` | Gemini AI Tutor endpoints |
| `GET` | `/api/notifications`, `GET /api/stats` | Admin notifications & aggregated Kaggle analytics |

---

## 10. Installation, `.env` Configuration & Running Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Husenappa112/Multi_digital_learning-6-12-.git
   cd Multi_digital_learning-6-12-
   ```
2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   # source venv/bin/activate # Linux / macOS
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure `.env`:**
   Copy `.env.example` to `.env` and add your Google Gemini API key:
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key
   FLASK_SECRET_KEY=change-this-secret-key
   PORT=8080
   ```
   *(Never commit `.env` to GitHub — it is listed in `.gitignore`.)*
5. **Run the Kaggle & NCERT ETL seed (optional, runs automatically if DB is empty):**
   ```bash
   python scripts/extract_kaggle_db.py --reset
   ```
6. **Start the application:**
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:8080` in your browser.

---

## 11. Automated Testing

Run the complete end-to-end test suite covering database seeding, Kaggle extraction, 12-language & RTL switching, Class 6–12 syllabus & 3 streams, PDF downloads, language translation, quizzes, custom logins, admin monitoring, and REST API CRUD:

```bash
python -m pytest -v
```

# Digital Library and Knowledge Sharing Platform for Government Schools (Classes 6–10)

A full-stack **Multilingual Digital Library & Knowledge Sharing Platform** built for Indian government school students and teachers (**Classes 6 to 10**), serving **official dataset textbook PDFs**, class-wise & unit-wise syllabi, video lessons, previous board papers, quizzes, and a built-in **5-language converter** across **English, Kannada, Hindi, Telugu, and Tamil**.

---

## Key Features
- **Login-First Security Gate (`/login`, `/register`):** Unauthenticated visitors must log in or create an account before accessing Home (`/`) or library pages.
- **Role-Based Portals:**
  - **Student Portal (`/login/student`):** Browse Class 6–10 syllabi, view/download real textbook PDFs in an embedded PDF viewer, bookmark books, save personal chapter revision notes (`/student/hub`), watch video lessons (`/videos`), and take auto-graded quizzes (`/quizzes`).
  - **Teacher Portal (`/login/teacher`):** Upload verified PDFs, teacher notes, lesson slides, and quizzes (`/teacher/upload`).
  - **Admin Console (`/login/admin`):** Inspect all registered user emails & accounts, monitor student/teacher online status & activity logs, upload new official syllabus PDFs, and broadcast announcements (`/admin`).
- **5 Supported Indian Languages:** `English`, `Kannada (ಕನ್ನಡ)`, `Hindi (हिन्दी)`, `Telugu (తెలుగు)`, `Tamil (தமிழ்)`.
- **5 Partner States with Kaggle Infrastructure Metrics:** `Karnataka`, `Andhra Pradesh`, `Telangana`, `Tamil Nadu`, and `Delhi` (`/states`).
- **Strict Uploaded Dataset Only (73 Official PDFs / 13 Units):** Serves real PDF textbooks directly from `static/dataset_pdfs/` with zero AI-generated placeholder PDFs and zero chatbot/API-key prompts.
- **Deterministic 5-Language Converter (`/api/translate`):** Translates subject headers & syllabus terms across the 5 languages and lists matching official textbook PDFs without external API failures.

---

## Dataset Coverage (Classes 6–10)
| Class | Subject | Language | Folder | Official PDFs |
|---|---|---|---|---|
| Class 6 | Hindi | Hindi | `hindi_hindi/` | 13 PDFs (`malhar-1.pdf` .. `malhar-13.pdf`) |
| Class 7 | Hindi | Hindi | `hindiofarts07/` | 10 PDFs (`ghkr101.pdf` .. `ghkr110.pdf`) |
| Class 8 | Social Science | Hindi | `hindi_social/` | 14 PDFs (`so1 (1).pdf` .. `so14.pdf`) |
| Class 9 | Mathematics | Tamil | `tamil_maths9th/` | 1 Part-1 Textbook PDF |
| Class 9 | Science | Tamil | `tamil_science9th/` | 1 Part-1 Textbook PDF |
| Class 10 | English | English | `english10/` + `english_engish10th/` | 7 PDFs (6 Unit PDFs + Part-1 Book) |
| Class 10 | Mathematics | English | `english_maths10th/` | 1 Part-2 Textbook PDF |
| Class 10 | Hindi | Hindi | `hindi/` | 22 PDFs (`k1.pdf` .. `k22.pdf`) |
| Class 10 | Telugu | Telugu | `telugu_telugu10th/` | 1 Part-1 Textbook PDF |
| Class 10 | Mathematics | Telugu | `telugu_maths10th/` | 1 Part-1 Textbook PDF |
| Class 10 | Science | Telugu | `telugu_science10th/` | 1 Part-1 Textbook PDF |
| Class 10 | Social Science | Telugu | `telugu_social10th/` | 1 Part-1 Textbook PDF |

---

## Running Locally
```bash
pip install -r requirements.txt
python scripts/extract_kaggle_db.py --reset
python app.py
```
Open `http://127.0.0.1:8080` in your browser.

---

## Automated Tests
```bash
python -m pytest -v
```

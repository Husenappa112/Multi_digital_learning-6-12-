"""Gemini AI & Syllabus-Grounded Chatbot for Classes 6 to 12 across 12 Indian Languages."""

import os
from google import genai
from google.genai import types

from database import get_db


def _gather_syllabus_context(query: str, grade: str, subject: str, state_name: str, language: str) -> dict:
    """Retrieve relevant Class 6-12 chapters, books, papers, and Kaggle NCERT Q&A from SQLite."""
    tokens = [t.strip().lower() for t in query.split() if len(t.strip()) >= 3][:6]

    with get_db() as con:
        # 1. Matching syllabus chapters
        ch_sql = """
            SELECT sc.id, sc.chapter_number, sc.chapter_title, sc.study_notes,
                   sc.teacher_relation_notes, su.grade, su.subject, su.board, su.unit_title
            FROM syllabus_chapters sc
            JOIN syllabus_units su ON su.id = sc.unit_id
            WHERE 1=1
        """
        ch_params: list = []
        if grade and grade != "All":
            ch_sql += " AND su.grade = ?"
            ch_params.append(grade)
        if subject and subject != "All Subjects":
            ch_sql += " AND su.subject = ?"
            ch_params.append(subject)
        if tokens:
            like_clauses = " OR ".join("lower(sc.chapter_title) LIKE ? OR lower(sc.study_notes) LIKE ?" for _ in tokens)
            ch_sql += f" AND ({like_clauses})"
            for tk in tokens:
                ch_params.extend([f"%{tk}%", f"%{tk}%"])
        ch_sql += " LIMIT 5"
        chapters = [dict(r) for r in con.execute(ch_sql, ch_params).fetchall()]

        # If keyword filter returned 0, fetch top chapters for that grade & subject
        if not chapters and grade != "All":
            fb_sql = """
                SELECT sc.id, sc.chapter_number, sc.chapter_title, sc.study_notes,
                       sc.teacher_relation_notes, su.grade, su.subject, su.board, su.unit_title
                FROM syllabus_chapters sc
                JOIN syllabus_units su ON su.id = sc.unit_id
                WHERE su.grade = ?
            """
            fb_params = [grade]
            if subject and subject != "All Subjects":
                fb_sql += " AND su.subject = ?"
                fb_params.append(subject)
            fb_sql += " LIMIT 5"
            chapters = [dict(r) for r in con.execute(fb_sql, fb_params).fetchall()]

        # 2. Matching Kaggle Q&A
        qa_sql = "SELECT question, answer, subject, grade FROM kaggle_curriculum_qa WHERE 1=1"
        qa_params: list = []
        if tokens:
            like_qa = " OR ".join("lower(question) LIKE ? OR lower(answer) LIKE ?" for _ in tokens)
            qa_sql += f" AND ({like_qa})"
            for tk in tokens:
                qa_params.extend([f"%{tk}%", f"%{tk}%"])
        qa_sql += " LIMIT 4"
        qa_rows = [dict(r) for r in con.execute(qa_sql, qa_params).fetchall()]

        # 3. Matching Previous Papers
        p_sql = "SELECT id, title, grade, subject, exam_year, questions_text FROM previous_papers WHERE 1=1"
        p_params: list = []
        if grade and grade != "All":
            p_sql += " AND grade = ?"
            p_params.append(grade)
        if subject and subject != "All Subjects":
            p_sql += " AND subject = ?"
            p_params.append(subject)
        p_sql += " LIMIT 2"
        papers = [dict(r) for r in con.execute(p_sql, p_params).fetchall()]

    return {"chapters": chapters, "kaggle_qa": qa_rows, "papers": papers}


def _build_local_fallback_reply(query: str, grade: str, subject: str, state_name: str, language: str, ctx: dict) -> str:
    """Provide a helpful offline syllabus-grounded response when Gemini API key is not yet set."""
    parts = [
        f"📘 **Government Syllabus Tutor ({state_name} • {grade} • {subject})**",
        f"_Responding from local NCERT/SCERT & Kaggle syllabus database (Language preference: {language}). Add your Gemini API key above anytime for full conversational Gemini AI explanations!_\n",
    ]
    if ctx["chapters"]:
        parts.append("**Relevant Syllabus Chapters & Teacher Notes:**")
        for ch in ctx["chapters"][:3]:
            parts.append(
                f"• **{ch['grade']} {ch['subject']} — {ch['chapter_title']}** ({ch['unit_title']})\n"
                f"  {ch['teacher_relation_notes']}"
            )
    if ctx["kaggle_qa"]:
        parts.append("\n**Extracted NCERT Q&A References:**")
        for qa in ctx["kaggle_qa"][:3]:
            parts.append(f"• **Q:** {qa['question']}\n  **A:** {qa['answer']}")
    if ctx["papers"]:
        parts.append("\n**Related Previous / Model Question Papers:**")
        for p in ctx["papers"]:
            parts.append(f"• {p['title']} ({p['exam_year']})")

    if not ctx["chapters"] and not ctx["kaggle_qa"]:
        parts.append(
            "I cover all basics and subjects for **Classes 6 to 12** (Kannada, English, Hindi, Mathematics, Science, "
            "Physics, Chemistry, Biology, Social Science, Computer Science & ICT). Try asking about a specific chapter "
            "such as *Rational Numbers*, *Photosynthesis*, *Force and Pressure*, *Python*, or *Indian Constitution*!"
        )
    return "\n".join(parts)


def ask_syllabus_tutor(
    message: str,
    grade: str = "Class 8",
    subject: str = "All Subjects",
    state_name: str = "Karnataka",
    language: str = "English",
    api_key: str | None = None,
) -> dict:
    """Answer student doubts using Google Gemini API (if key provided) grounded in Class 6-12 syllabus."""
    ctx = _gather_syllabus_context(message, grade, subject, state_name, language)
    resolved_key = (api_key or os.environ.get("GEMINI_API_KEY") or "").strip()

    if not resolved_key or resolved_key == "your_gemini_api_key_here":
        return {
            "reply": _build_local_fallback_reply(message, grade, subject, state_name, language, ctx),
            "engine": "syllabus-local",
            "gemini_configured": False,
            "sources": [ch["chapter_title"] for ch in ctx["chapters"]],
        }

    context_blocks = []
    for ch in ctx["chapters"]:
        context_blocks.append(f"[{ch['grade']} | {ch['subject']} | {ch['unit_title']} | {ch['chapter_title']}]\n{ch['teacher_relation_notes']}")
    for qa in ctx["kaggle_qa"]:
        context_blocks.append(f"[NCERT QA] Q: {qa['question']} | A: {qa['answer']}")
    context_text = "\n\n".join(context_blocks) or "General NCERT & Indian State Board (DSERT/SCERT) Classes 6 to 12 curriculum."

    system_instruction = (
        "You are an expert, friendly Indian Government School Teacher and Tutor for Classes 6 to 12 "
        "(NCERT, Karnataka DSERT/KTBS, and all State SCERT Boards). "
        "You cover ALL fundamentals and ALL subjects from Class 6 to Class 12: Regional Languages (Kannada, Tamil, Telugu, Marathi, Bengali, Malayalam, Gujarati, Odia, Punjabi, Urdu), "
        "English, Hindi, Mathematics, Science, Physics, Chemistry, Biology, Social Science (History, Geography, Civics, Economics), Computer Science & ICT, and Accountancy. "
        f"Current student context — State: {state_name}, Class: {grade}, Subject: {subject}, Preferred Language: {language}. "
        f"Explain clearly step-by-step in {language} (using clear simple terms, formulas, real-life connections, and exam tips). "
        "Strictly adhere to government school syllabi."
    )

    prompt = (
        f"Syllabus Reference Context:\n{context_text}\n\n"
        f"Student Question ({grade}, {subject}, {state_name}):\n{message}"
    )

    last_err = None
    for model_id in ("gemini-2.5-flash", "gemini-flash-latest"):
        try:
            client = genai.Client(api_key=resolved_key)
            response = client.models.generate_content(
                model=model_id,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    max_output_tokens=1024,
                ),
            )
            return {
                "reply": response.text or "No response generated.",
                "engine": f"gemini:{model_id}",
                "gemini_configured": True,
                "sources": [ch["chapter_title"] for ch in ctx["chapters"]],
            }
        except Exception as exc:
            last_err = str(exc)

    fallback = _build_local_fallback_reply(message, grade, subject, state_name, language, ctx)
    return {
        "reply": f"⚠️ Gemini API call returned an error (`{last_err}`). Falling back to local syllabus notes:\n\n{fallback}",
        "engine": "syllabus-local-fallback",
        "gemini_configured": True,
        "error": last_err,
        "sources": [ch["chapter_title"] for ch in ctx["chapters"]],
    }


MULTILINGUAL_TERM_GLOSSARY = {
    "Kannada": {
        "heading": "ಕನ್ನಡ ಅನುವಾದ ಮತ್ತು ಪಠ್ಯ ಸಾರಾಂಶ (Kannada Syllabus Translation)",
        "terms": "Social Science = ಸಮಾಜ ವಿಜ್ಞಾನ | History = ಇತಿಹಾಸ | Geography = ಭೂಗೋಳಶಾಸ್ತ್ರ | Civics = ಪೌರನೀತಿ | Economics = ಅರ್ಥಶಾಸ್ತ್ರ | Science = ವಿಜ್ಞಾನ | Mathematics = ಗಣಿತ | Constitution = ಸಂವಿಧಾನ | Democracy = ಪ್ರಜಾಪ್ರಭುತ್ವ | Agriculture = ಕೃಷಿ | Industry = ಕೈಗಾರಿಕೆ",
    },
    "Hindi": {
        "heading": "हिन्दी अनुवाद एवं पाठ्यक्रम सारांश (Hindi Syllabus Translation)",
        "terms": "Social Science = सामाजिक विज्ञान | History = इतिहास | Geography = भूगोल | Civics = नागरिक शास्त्र | Economics = अर्थशास्त्र | Science = विज्ञान | Mathematics = गणित | Constitution = संविधान | Democracy = लोकतंत्र | Agriculture = कृषि | Industry = उद्योग",
    },
    "Tamil": {
        "heading": "தமிழ் மொழிபெயர்ப்பு மற்றும் பாடச் சுருக்கம் (Tamil Syllabus Translation)",
        "terms": "Social Science = சமூக அறிவியல் | History = வரலாறு | Geography = புவியியல் | Civics = குடிமையியல் | Economics = பொருளியல் | Science = அறிவியல் | Mathematics = கணிதம்",
    },
    "Telugu": {
        "heading": "తెలుగు అనువాదం మరియు పాఠ్య సారాంశం (Telugu Syllabus Translation)",
        "terms": "Social Science = సాంఘిక శాస్త్రం | History = చరిత్ర | Geography = భూగోళ శాస్త్రం | Civics = పౌరశాస్త్రం | Economics = అర్థశాస్త్రం | Science = ವಿజ్ఞాన శాస్త్రం | Mathematics = గణితం",
    },
    "Marathi": {
        "heading": "मराठी भाषांतर व अभ्यासक्रम सारांश (Marathi Syllabus Translation)",
        "terms": "Social Science = सामाजिक शास्त्र | History = इतिहास | Geography = भूगोल | Civics = नागरिकशास्त्र | Economics = अर्थशास्त्र | Science = विज्ञान | Mathematics = गणित",
    },
}


def translate_educational_text(
    text: str,
    target_language: str,
    subject: str = "Social Science",
    grade: str = "Class 8",
    api_key: str | None = None,
) -> dict:
    """Convert syllabus chapter/study text into the student's chosen language."""
    resolved_key = (api_key or os.environ.get("GEMINI_API_KEY") or "").strip()
    if resolved_key and resolved_key != "your_gemini_api_key_here":
        for model_id in ("gemini-2.5-flash", "gemini-flash-latest"):
            try:
                client = genai.Client(api_key=resolved_key)
                response = client.models.generate_content(
                    model=model_id,
                    contents=(
                        f"Translate and clearly explain the following {grade} {subject} government-school syllabus material "
                        f"into {target_language}. Preserve technical terms in brackets and use student-friendly formatting:\n\n{text[:5000]}"
                    ),
                    config=types.GenerateContentConfig(max_output_tokens=1500),
                )
                return {"translated_text": response.text or text, "engine": f"gemini:{model_id}", "target_language": target_language}
            except Exception:
                continue

    # Offline syllabus-grounded bilingual conversion + matching DB resources
    with get_db() as con:
        native_books = [
            dict(r)
            for r in con.execute(
                "SELECT title, description FROM books WHERE language = ? AND (subject = ? OR ? = 'All') LIMIT 3",
                (target_language, subject, subject),
            ).fetchall()
        ]
    gloss = MULTILINGUAL_TERM_GLOSSARY.get(
        target_language,
        {"heading": f"{target_language} Syllabus Study Conversion", "terms": f"Subject: {subject} | Level: {grade}"},
    )
    extra = "\n".join(f"• {b['title']}: {b['description']}" for b in native_books)
    converted = (
        f"{gloss['heading']}\n"
        f"{'=' * 56}\n"
        f"Key {target_language} Terminology:\n{gloss['terms']}\n\n"
        f"Matching {target_language} Medium Resources in Library:\n"
        f"{extra or 'Use the E-Books / Syllabus filter to open full medium textbooks.'}\n\n"
        f"Original Study Text ({grade} {subject}):\n{text[:1800]}\n\n"
        f"[Tip: Add your GEMINI_API_KEY in .env to enable full paragraph-by-paragraph AI translation into {target_language}.]"
    )
    return {"translated_text": converted, "engine": "bilingual-syllabus-glossary", "target_language": target_language}

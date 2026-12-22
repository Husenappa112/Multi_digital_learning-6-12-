"""Deterministic 5-language syllabus & terminology converter (no external API errors)."""

from database import get_db

SUBJECT_TRANSLATIONS = {
    "English": {
        "English": "English",
        "Kannada": "Kannada",
        "Hindi": "Hindi",
        "Telugu": "Telugu",
        "Tamil": "Tamil",
        "Mathematics": "Mathematics",
        "Science": "Science",
        "Social Science": "Social Science",
    },
    "Kannada": {
        "English": "ಇಂಗ್ಲಿಷ್ (English)",
        "Kannada": "ಕನ್ನಡ (Kannada)",
        "Hindi": "ಹಿಂದಿ (Hindi)",
        "Telugu": "ತೆಲುಗು (Telugu)",
        "Tamil": "ತಮಿಳು (Tamil)",
        "Mathematics": "ಗಣಿತ (Mathematics)",
        "Science": "ವಿಜ್ಞಾನ (Science)",
        "Social Science": "ಸಮಾಜ ವಿಜ್ಞಾನ (Social Science)",
    },
    "Hindi": {
        "English": "अंग्रेजी (English)",
        "Kannada": "कन्नड़ (Kannada)",
        "Hindi": "हिन्दी (Hindi)",
        "Telugu": "तेलुगु (Telugu)",
        "Tamil": "तमिल (Tamil)",
        "Mathematics": "गणित (Mathematics)",
        "Science": "विज्ञान (Science)",
        "Social Science": "सामाजिक विज्ञान (Social Science)",
    },
    "Telugu": {
        "English": "ఇంగ్లీష్ (English)",
        "Kannada": "కన్నడ (Kannada)",
        "Hindi": "హిందీ (Hindi)",
        "Telugu": "తెలుగు (Telugu)",
        "Tamil": "తమిళం (Tamil)",
        "Mathematics": "గణితం (Mathematics)",
        "Science": "విజ్ఞాన శాస్త్రం (Science)",
        "Social Science": "సాంఘిక శాస్త్రం (Social Science)",
    },
    "Tamil": {
        "English": "ஆங்கிலம் (English)",
        "Kannada": "கன்னடம் (Kannada)",
        "Hindi": "இந்தி (Hindi)",
        "Telugu": "தெலுங்கு (Telugu)",
        "Tamil": "தமிழ் (Tamil)",
        "Mathematics": "கணிதம் (Mathematics)",
        "Science": "அறிவியல் (Science)",
        "Social Science": "சமூக அறிவியல் (Social Science)",
    },
}

KEY_TERMS = {
    "English": "Unit = Unit / Chapter | Textbook = Official Textbook | Part 1 / Part 2 = Syllabus Parts | Algebra / Geometry = Mathematics | Physics / Chemistry / Biology = Science | History / Geography / Civics = Social Science",
    "Kannada": "ಘಟಕ = Unit | ಅಧ್ಯಾಯ = Chapter | ಪಠ್ಯಪುಸ್ತಕ = Textbook | ಭಾಗ 1 / ಭಾಗ 2 = Part 1 / Part 2 | ಬೀಜಗಣಿತ / ರೇಖಾಗಣಿತ = Algebra / Geometry | ಇತಿಹಾಸ / ಭೂಗೋಳ / ಪೌರನೀತಿ = History / Geography / Civics",
    "Hindi": "इकाई = Unit | अध्याय = Chapter | पाठ्यपुस्तक = Textbook | भाग 1 / भाग 2 = Part 1 / Part 2 | बीजगणित / ज्यामिति = Algebra / Geometry | इतिहास / भूगोल / नागरिक शास्त्र = History / Geography / Civics",
    "Telugu": "యూనిట్ = Unit | అధ్యాయం = Chapter | పాఠ్యపుస్తకం = Textbook | భాగం 1 / భాగం 2 = Part 1 / Part 2 | బీజగణితం / రేఖాగణితం = Algebra / Geometry | చరిత్ర / భూగోళం / పౌరశాస్త్రం = History / Geography / Civics",
    "Tamil": "அலகு = Unit | அத்தியாயம் = Chapter | பாடநூல் = Textbook | பகுதி 1 / பகுதி 2 = Part 1 / Part 2 | இயற்கணிதம் / வடிவியல் = Algebra / Geometry | வரலாறு / புவியியல் / குடிமையியல் = History / Geography / Civics",
}


def convert_subject_to_language(target_language: str, subject: str = "Social Science", grade: str = "Class 10") -> dict:
    """Convert syllabus metadata and find real matching official PDFs in the target language."""
    lang = target_language if target_language in SUBJECT_TRANSLATIONS else "English"
    translated_subject = SUBJECT_TRANSLATIONS[lang].get(subject, subject)

    with get_db() as con:
        matching_books = [
            dict(r)
            for r in con.execute(
                """
                SELECT id, title, grade, subject, language, full_pdf_url
                FROM books
                WHERE language = ? AND (subject = ? OR subject = ?)
                ORDER BY CASE WHEN grade = ? THEN 0 ELSE 1 END, id ASC
                LIMIT 10
                """,
                (lang, subject, lang, grade),
            ).fetchall()
        ]
        if not matching_books:
            matching_books = [
                dict(r)
                for r in con.execute(
                    "SELECT id, title, grade, subject, language, full_pdf_url FROM books WHERE language = ? ORDER BY id ASC LIMIT 8",
                    (lang,),
                ).fetchall()
            ]

    lines = [
        f"Subject in {lang}: {translated_subject}",
        f"Syllabus Terms ({lang}): {KEY_TERMS[lang]}",
        "",
        f"Official {lang} Medium Dataset PDFs Available:",
    ]
    if matching_books:
        for b in matching_books:
            lines.append(f"• [{b['grade']} • {b['subject']}] {b['title']} -> {b['full_pdf_url']}")
    else:
        lines.append(f"• No {lang} PDF was included in the uploaded dataset for {grade} {subject} yet.")

    return {
        "target_language": lang,
        "translated_subject": translated_subject,
        "translated_text": "\n".join(lines),
        "matching_books": matching_books,
        "engine": "verified-dataset-converter",
    }

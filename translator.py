"""Deterministic 5-language syllabus converter, search normalizer, and YouTube lesson links."""

import re
from urllib.parse import quote_plus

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

YOUTUBE_CHANNEL_META = [
    ("English", "English", "NCERT Official / DIKSHA", "NCERT"),
    ("Kannada", "ಕನ್ನಡ", "DSERT Samveda", "DSERT Karnataka Samveda"),
    ("Hindi", "हिन्दी", "PM eVIDYA NCERT", "NCERT PM eVIDYA"),
    ("Telugu", "తెలుగు", "T-SAT / AP SCERT", "SCERT Telangana AP T-SAT"),
    ("Tamil", "தமிழ்", "Kalvi TV / TN SCERT", "Samacheer Kalvi TV"),
]

SEARCH_ALIASES = {
    "6th": "class 6",
    "7th": "class 7",
    "8th": "class 8",
    "9th": "class 9",
    "10th": "class 10",
    "math": "mathematics",
    "maths": "mathematics",
    "sci": "science",
    "ss": "social science",
    "sst": "social science",
    "social": "social science",
    "eng": "english",
    "hin": "hindi",
    "kan": "kannada",
    "tel": "telugu",
    "tam": "tamil",
}


def normalize_search_tokens(raw_query: str) -> list[str]:
    """Expand abbreviations and return clean lowercase search tokens."""
    cleaned = re.sub(r"[^a-zA-Z0-9\u0900-\u0D7F\s]+", " ", (raw_query or "").lower()).strip()
    if not cleaned:
        return []
    tokens: list[str] = []
    for part in cleaned.split():
        mapped = SEARCH_ALIASES.get(part, part)
        for sub in mapped.split():
            if len(sub) >= 2 and sub not in tokens:
                tokens.append(sub)
    return tokens


def build_youtube_links(
    subject: str = "",
    grade: str = "",
    topic: str = "",
    state: str = "",
) -> list[dict]:
    """Build related official educational YouTube lesson links across all 5 languages."""
    clean_topic = re.sub(r"\(Units?\s*\d+[-–]\d+\)|\(20\d{2}-\d{2}\)", "", topic or "").strip()
    parts = [p for p in (grade, subject, clean_topic) if p and p != "All"]
    base = " ".join(parts) if parts else "NCERT Class 6 to 10 Government School"

    links = []
    for lang, native, channel, board_hint in YOUTUBE_CHANNEL_META:
        # Avoid repeating the language name if subject already equals language
        lang_tag = "" if lang.lower() in base.lower() else f"in {lang}"
        state_hint = state if (lang == "Kannada" and state == "Karnataka") else board_hint
        query = f"{state_hint} {base} {lang_tag}".strip()
        links.append(
            {
                "language": lang,
                "native_name": native,
                "channel": channel,
                "query": query,
                "url": f"https://www.youtube.com/results?search_query={quote_plus(query)}",
            }
        )
    return links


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

    yt = next((y for y in build_youtube_links(subject=subject, grade=grade) if y["language"] == lang), None)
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

    if yt:
        lines.append("")
        lines.append(f"Related YouTube Lesson ({yt['channel']}): {yt['url']}")

    return {
        "target_language": lang,
        "translated_subject": translated_subject,
        "translated_text": "\n".join(lines),
        "matching_books": matching_books,
        "youtube_url": yt["url"] if yt else "",
        "engine": "verified-dataset-converter",
    }

"""Multilingual UI strings and metadata for Classes 6-10 in 5 Indian languages."""

LANGUAGES = [
    {"code": "en", "name": "English", "native_name": "English", "script_name": "Latin", "direction": "ltr", "primary_states": "Karnataka, Delhi (NCERT English Medium)"},
    {"code": "kn", "name": "Kannada", "native_name": "ಕನ್ನಡ", "script_name": "Kannada", "direction": "ltr", "primary_states": "Karnataka (DSERT / KTBS)"},
    {"code": "hi", "name": "Hindi", "native_name": "हिन्दी", "script_name": "Devanagari", "direction": "ltr", "primary_states": "Delhi / NCERT Hindi Medium"},
    {"code": "te", "name": "Telugu", "native_name": "తెలుగు", "script_name": "Telugu", "direction": "ltr", "primary_states": "Andhra Pradesh, Telangana, Karnataka (Telugu Medium)"},
    {"code": "ta", "name": "Tamil", "native_name": "தமிழ்", "script_name": "Tamil", "direction": "ltr", "primary_states": "Tamil Nadu, Karnataka (Tamil Medium)"},
]

LANGUAGE_BY_NAME = {lang["name"]: lang for lang in LANGUAGES}
LANGUAGE_BY_CODE = {lang["code"]: lang for lang in LANGUAGES}

ALLOWED_STATES = [
    "Karnataka",
    "Andhra Pradesh",
    "Telangana",
    "Tamil Nadu",
    "Delhi",
]

GOVT_BOARDS = [
    "DSERT / KTBS Karnataka",
    "NCERT (Central / State Syllabus)",
    "SCERT Tamil Nadu (Samacheer Kalvi)",
    "SCERT Telangana",
    "SCERT Andhra Pradesh",
]

GRADES = ["Class 6", "Class 7", "Class 8", "Class 9", "Class 10"]

SUBJECTS = [
    "English",
    "Kannada",
    "Hindi",
    "Telugu",
    "Tamil",
    "Mathematics",
    "Science",
    "Social Science",
]

CLASS_SUBJECTS = {
    "Class 6": ["Hindi", "English", "Kannada", "Mathematics", "Science", "Social Science"],
    "Class 7": ["Hindi", "English", "Kannada", "Mathematics", "Science", "Social Science"],
    "Class 8": ["Social Science", "English", "Kannada", "Hindi", "Mathematics", "Science"],
    "Class 9": ["Mathematics", "Science", "Tamil", "English", "Kannada", "Hindi", "Social Science"],
    "Class 10": ["English", "Hindi", "Telugu", "Mathematics", "Science", "Social Science", "Kannada"],
}

RESOURCE_TYPES = [
    "Official Textbook PDF",
    "Unit-Wise Dataset PDF",
]

UI_STRINGS = {
    "English": {
        "brand": "Govt School Digital Library",
        "nav_about": "About",
        "nav_library": "Official PDFs",
        "nav_syllabus": "Class 6-10 Syllabus",
        "nav_papers": "Question Papers",
        "nav_videos": "Videos",
        "nav_quizzes": "Quizzes",
        "nav_states": "State Data",
        "nav_upload": "Teacher Upload",
        "nav_admin": "Admin Console",
        "nav_api": "API Docs",
        "nav_logout": "Logout",
        "nav_login": "Login",
        "nav_register": "Register",
        "hero_title": "Government Syllabus Digital Library (Classes 6–10) in 5 Languages",
        "hero_sub": "Access official unit-wise textbook PDFs, previous question papers, video lessons, and quizzes in English, Kannada, Hindi, Telugu, and Tamil.",
        "search_placeholder": "Search title, subject, unit, or class...",
        "read_online": "Open PDF",
        "download": "Download PDF",
        "watch_lesson": "Watch Lesson",
        "take_quiz": "Start Quiz",
        "govt_only_badge": "Verified Government Syllabus (Classes 6–10)",
    },
    "Kannada": {
        "brand": "ಸರ್ಕಾರಿ ಶಾಲಾ ಡಿಜಿಟಲ್ ಗ್ರಂಥಾಲಯ",
        "nav_about": "ಮಾಹಿತಿ",
        "nav_library": "ಅಧಿಕೃತ PDF ಗಳು",
        "nav_syllabus": "6–10 ಪಠ್ಯಕ್ರಮ",
        "nav_papers": "ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು",
        "nav_videos": "ವೀಡಿಯೊಗಳು",
        "nav_quizzes": "ರಸಪ್ರಶ್ನೆಗಳು",
        "nav_states": "ರಾಜ್ಯ ಮಾಹಿತಿ",
        "nav_upload": "ಶಿಕ್ಷಕರ ಅಪ್‌ಲೋಡ್",
        "nav_admin": "ನಿರ್ವಹಣೆ",
        "nav_api": "API",
        "nav_logout": "ಲಾಗ್‌ಔಟ್",
        "nav_login": "ಲಾಗಿನ್",
        "nav_register": "ನೋಂದಣಿ",
        "hero_title": "5 ಭಾಷೆಗಳಲ್ಲಿ ಸರ್ಕಾರಿ ಪಠ್ಯಕ್ರಮದ ಡಿಜಿಟಲ್ ಗ್ರಂಥಾಲಯ (ತರಗತಿ 6–10)",
        "hero_sub": "ಇಂಗ್ಲಿಷ್, ಕನ್ನಡ, ಹಿಂದಿ, ತೆಲುಗು ಮತ್ತು ತಮಿಳಿನಲ್ಲಿ ಅಧಿಕೃತ ಘಟಕವಾರು ಪಠ್ಯಪುಸ್ತಕ PDF ಗಳು, ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು ಮತ್ತು ರಸಪ್ರಶ್ನೆಗಳು.",
        "search_placeholder": "ಶೀರ್ಷಿಕೆ, ವಿಷಯ ಅಥವಾ ಘಟಕವನ್ನು ಹುಡುಕಿ...",
        "read_online": "PDF ತೆರೆಯಿರಿ",
        "download": "PDF ಡೌನ್‌ಲೋಡ್",
        "watch_lesson": "ಪಾಠ ವೀಕ್ಷಿಸಿ",
        "take_quiz": "ರಸಪ್ರಶ್ನೆ ಪ್ರಾರಂಭಿಸಿ",
        "govt_only_badge": "ಅಧಿಕೃತ ಸರ್ಕಾರಿ ಪಠ್ಯಕ್ರಮ (6–10)",
    },
    "Hindi": {
        "brand": "सरकारी स्कूल डिजिटल पुस्तकालय",
        "nav_about": "परिचय",
        "nav_library": "आधिकारिक PDF",
        "nav_syllabus": "कक्षा 6–10 पाठ्यक्रम",
        "nav_papers": "प्रश्नपत्र",
        "nav_videos": "वीडियो पाठ",
        "nav_quizzes": "प्रश्नोत्तरी",
        "nav_states": "राज्य डेटा",
        "nav_upload": "शिक्षक अपलोड",
        "nav_admin": "प्रबंधन",
        "nav_api": "API",
        "nav_logout": "लॉगआउट",
        "nav_login": "लॉगिन",
        "nav_register": "पंजीकरण",
        "hero_title": "5 भाषाओं में सरकारी पाठ्यक्रम डिजिटल पुस्तकालय (कक्षा 6–10)",
        "hero_sub": "अंग्रेजी, कन्नड़, हिन्दी, तेलुगु और तमिल में आधिकारिक इकाई-वार पाठ्यपुस्तक PDF, प्रश्नपत्र और प्रश्नोत्तरी।",
        "search_placeholder": "शीर्षक, विषय या इकाई खोजें...",
        "read_online": "PDF खोलें",
        "download": "PDF डाउनलोड करें",
        "watch_lesson": "पाठ देखें",
        "take_quiz": "क्विज़ शुरू करें",
        "govt_only_badge": "प्रमाणित सरकारी पाठ्यक्रम (6–10)",
    },
    "Telugu": {
        "brand": "ప్రభుత్వ పాఠశాల డిజిటల్ లైబ్రరీ",
        "nav_about": "గురించి",
        "nav_library": "అధికారిక PDFలు",
        "nav_syllabus": "6–10 సిలబస్",
        "nav_papers": "ప్రశ్నాపత్రాలు",
        "nav_videos": "వీడియో పాఠాలు",
        "nav_quizzes": "క్విజ్‌లు",
        "nav_states": "రాష్ట్ర డేటా",
        "nav_upload": "టీచర్ అప్‌లోడ్",
        "nav_admin": "నిర్వహణ",
        "nav_api": "API",
        "nav_logout": "లాగౌట్",
        "nav_login": "లాగిన్",
        "nav_register": "నమోదు",
        "hero_title": "5 భాషల్లో ప్రభుత్వ సిలబస్ డిజిటల్ లైబ్రరీ (6–10 తరగతులు)",
        "hero_sub": "ఇంగ్లీష్, కన్నడ, హిందీ, తెలుగు మరియు తమిళంలో అధికారిక యూనిట్ వారీ పాఠ్యపుస్తక PDFలు మరియు క్విజ్‌లు.",
        "search_placeholder": "శీర్షిక, విషయం లేదా యూనిట్ శోధించండి...",
        "read_online": "PDF తెరవండి",
        "download": "PDF డౌన్‌లోడ్",
        "watch_lesson": "పాఠం చూడండి",
        "take_quiz": "క్విజ్ ప్రారంభించండి",
        "govt_only_badge": "అధికారిక ప్రభుత్వ సిలబస్ (6–10)",
    },
    "Tamil": {
        "brand": "அரசுப் பள்ளி டிஜிட்டல் நூலகம்",
        "nav_about": "பற்றி",
        "nav_library": "அதிகாரப்பூர்வ PDFகள்",
        "nav_syllabus": "6–10 பாடத்திட்டம்",
        "nav_papers": "வினாத்தாள்கள்",
        "nav_videos": "வீடியோ பாடங்கள்",
        "nav_quizzes": "வினாடி வினா",
        "nav_states": "மாநில தரவு",
        "nav_upload": "ஆசிரியர் பதிவேற்றம்",
        "nav_admin": "நிர்வாகம்",
        "nav_api": "API",
        "nav_logout": "வெளியேறு",
        "nav_login": "உள்நுழை",
        "nav_register": "பதிவு செய்",
        "hero_title": "5 மொழிகளில் அரசுப் பாடத்திட்ட டிஜிட்டல் நூலகம் (வகுப்பு 6–10)",
        "hero_sub": "ஆங்கிலம், கன்னடம், இந்தி, தெலுங்கு மற்றும் தமிழில் அதிகாரப்பூர்வ அலகு வாரியான பாடநூல் PDFகள் மற்றும் வினாடி வினாக்கள்.",
        "search_placeholder": "தலைப்பு, பாடம் அல்லது அலகைத் தேடுங்கள்...",
        "read_online": "PDF திற",
        "download": "PDF பதிவிறக்கு",
        "watch_lesson": "பாடம் பார்",
        "take_quiz": "வினாடி வினா தொடங்கு",
        "govt_only_badge": "அங்கீகரிக்கப்பட்ட அரசு பாடத்திட்டம் (6–10)",
    },
}


def get_ui_strings(lang_name: str) -> dict:
    """Return UI translation strings for the requested language, falling back to English."""
    base = UI_STRINGS["English"].copy()
    if lang_name in UI_STRINGS:
        base.update(UI_STRINGS[lang_name])
    return base

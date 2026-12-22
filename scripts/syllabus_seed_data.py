"""Official State Government Syllabus Board mappings and 5-language curriculum data (English, Kannada, Hindi, Telugu, Tamil)."""

STATE_BOARD_MAP = {
    "Andaman and Nicobar Islands": ("NCERT-AN", "NCERT / Directorate of Education A&N", "English", ["en", "hi", "ta", "te"], "Follows CBSE/NCERT government syllabus with multilingual medium support in English, Hindi, Tamil, and Telugu."),
    "Andhra Pradesh": ("SCERT-AP", "SCERT Andhra Pradesh (BSEAP)", "Telugu", ["te", "en", "hi"], "AP SCERT & NCERT-aligned bilingual textbooks in Telugu and English medium for Classes 6 to 12."),
    "Arunachal Pradesh": ("NCERT-AR", "Directorate of School Education / NCERT", "English", ["en", "hi"], "NCERT/CBSE government syllabus adopted across state government schools from Class 6 to 12."),
    "Assam": ("SCERT-AS", "SCERT Assam / SEBA & AHSEC", "English", ["en", "hi"], "Assam State Government syllabus aligned with NCERT for Science and Mathematics."),
    "Bihar": ("SCERT-BR", "SCERT Bihar / BSEB", "Hindi", ["hi", "en"], "Bihar State Textbook Publishing Corporation (BSTBPC) & SCERT syllabus in Hindi and English medium."),
    "Chandigarh": ("SCERT-CH", "SCERT Chandigarh / NCERT", "English", ["en", "hi"], "NCERT curriculum implemented across Chandigarh Government Model Schools in English and Hindi."),
    "Chhattisgarh": ("SCERT-CG", "SCERT Chhattisgarh / CGBSE", "Hindi", ["hi", "en"], "Chhattisgarh State Board & NCERT-aligned textbooks in Hindi and English medium for Classes 6 to 12."),
    "Dadra and Nagar Haveli and Daman and Diu": ("NCERT-DD", "Directorate of Education / NCERT", "English", ["en", "hi"], "Government schools follow NCERT syllabi in English and Hindi."),
    "Delhi": ("SCERT-DL", "SCERT Delhi / DoE & NCERT", "Hindi", ["hi", "en"], "Delhi Government Schools follow NCERT textbooks enriched with SCERT Delhi curricula."),
    "Goa": ("SCERT-GA", "SCERT Goa / GBSHSE", "English", ["en", "hi"], "Goa Board & SCERT syllabus using NCERT Science/Math and English/Hindi textbooks."),
    "Gujarat": ("GCERT-GJ", "GCERT / GSEB Gujarat", "English", ["en", "hi"], "Gujarat Council of Educational Research & Training (GCERT) textbooks integrated with NCERT standards for Classes 6 to 12."),
    "Haryana": ("SCERT-HR", "SCERT Haryana / HBSE", "Hindi", ["hi", "en"], "Haryana Board of School Education (HBSE) government syllabus following NCERT Science, Math, and Social Science."),
    "Himachal Pradesh": ("SCERT-HP", "SCERT Solan / HPBOSE", "Hindi", ["hi", "en"], "Himachal Pradesh Board of School Education (HPBOSE) NCERT-aligned textbooks in Hindi and English."),
    "Jammu and Kashmir": ("JKBOSE-JK", "JKBOSE / SCERT Jammu & Kashmir", "English", ["en", "hi"], "JKBOSE & SCERT J&K unified curriculum merged with NCERT standards in English and Hindi medium."),
    "Jharkhand": ("JCERT-JH", "JCERT / JAC Jharkhand", "Hindi", ["hi", "en"], "Jharkhand Council of Educational Research & Training (JCERT) NCERT-based syllabus in Hindi and English."),
    "Karnataka": ("DSERT-KA", "DSERT Karnataka / KTBS & KSEAB", "Kannada", ["kn", "en", "hi", "ta", "te"], "Department of State Educational Research and Training (DSERT) & KTBS textbooks in Kannada, English, Hindi, Tamil, and Telugu mediums."),
    "Kerala": ("SCERT-KL", "SCERT Kerala / Samagra", "English", ["en", "ta", "kn"], "SCERT Kerala Samagra syllabus with English, Tamil, and Kannada medium support."),
    "Ladakh": ("NCERT-LA", "DIET / JKBOSE & NCERT Ladakh", "English", ["en", "hi"], "NCERT/CBSE syllabus adopted across Ladakh government schools."),
    "Lakshadweep": ("SCERT-LD", "NCERT Lakshadweep", "English", ["en", "hi"], "NCERT curriculum taught across Lakshadweep government schools."),
    "Madhya Pradesh": ("SCERT-MP", "Rajya Shiksha Kendra / MPBSE", "Hindi", ["hi", "en"], "MP Board (MPBSE) & Rajya Shiksha Kendra syllabus aligned with NCERT textbooks in Hindi and English."),
    "Maharashtra": ("SCERT-MH", "SCERT Maharashtra / Balbharati (MSBSHSE)", "English", ["en", "hi", "kn", "te"], "Maharashtra State Bureau of Textbook Production (Balbharati) & SCERT syllabus across English, Hindi, Kannada, and Telugu mediums."),
    "Manipur": ("SCERT-MN", "SCERT Manipur / BOSEM & COHSEM", "English", ["en", "hi"], "Board of Secondary Education Manipur (BOSEM) NCERT-aligned government syllabus."),
    "Meghalaya": ("SCERT-ML", "DERT Meghalaya / MBOSE", "English", ["en", "hi"], "MBOSE & DERT Meghalaya government school syllabus aligned with NCERT frameworks."),
    "Mizoram": ("SCERT-MZ", "SCERT Mizoram / MBSE", "English", ["en", "hi"], "Mizoram Board of School Education (MBSE) & SCERT syllabus following NCERT standards."),
    "Nagaland": ("SCERT-NL", "SCERT Nagaland / NBSE", "English", ["en", "hi"], "Nagaland Board of School Education (NBSE) NCERT-aligned curriculum in English medium."),
    "Odisha": ("OSEPA-OD", "SCERT Odisha / BSE Odisha (OSEPA)", "English", ["en", "hi", "te"], "Odisha School Education Programme Authority (OSEPA) & BSE Odisha textbooks aligned with NCERT."),
    "Puducherry": ("SCERT-PY", "SCERT Tamil Nadu / Puducherry DoE", "Tamil", ["ta", "en", "te"], "Follows Tamil Nadu Samacheer Kalvi and AP SCERT (Yanam) government syllabi."),
    "Punjab": ("PSEB-PB", "PSEB / SCERT Punjab", "Hindi", ["en", "hi"], "Punjab School Education Board (PSEB) & SCERT Punjab NCERT-aligned textbooks."),
    "Rajasthan": ("RSCERT-RJ", "RSCERT / RBSE Rajasthan", "Hindi", ["hi", "en"], "Rajasthan State Council of Educational Research & Training (RSCERT) & RBSE NCERT-based textbooks."),
    "Sikkim": ("SCERT-SK", "SCERT Sikkim / NCERT", "English", ["en", "hi"], "Sikkim SCERT & NCERT curriculum across all government schools."),
    "Tamil Nadu": ("SCERT-TN", "SCERT Tamil Nadu (Samacheer Kalvi)", "Tamil", ["ta", "en", "te", "kn"], "Tamil Nadu State Council of Educational Research and Training (Samacheer Kalvi) uniform government school syllabus."),
    "Telangana": ("SCERT-TG", "SCERT Telangana / BSE Telangana", "Telugu", ["te", "en", "hi"], "SCERT Telangana textbooks in Telugu, English, and Hindi mediums for Classes 6 to 12."),
    "Tripura": ("SCERT-TR", "SCERT Tripura / TBSE", "English", ["en", "hi"], "Tripura Board of Secondary Education (TBSE) & SCERT NCERT-aligned textbooks."),
    "Uttar Pradesh": ("SCERT-UP", "SCERT Uttar Pradesh / UPMSP", "Hindi", ["hi", "en"], "Uttar Pradesh Madhyamik Shiksha Parishad (UPMSP) & Basic Shiksha Parishad NCERT-aligned textbooks."),
    "Uttarakhand": ("SCERT-UK", "SCERT Uttarakhand / UBSE", "Hindi", ["hi", "en"], "Uttarakhand Board of School Education (UBSE) & SCERT NCERT-based government syllabus."),
    "West Bengal": ("SCERT-WB", "SCERT West Bengal / WBBSE & WBCHSE", "English", ["en", "hi"], "West Bengal Board of Secondary Education (WBBSE) textbooks aligned with NCERT."),
}


BOOKS_SEED = [
    # --- KANNADA (Karnataka DSERT / KTBS) ---
    {
        "title": "ಗಣಿತ — ಅಧ್ಯಾಯ 1: ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳು (Class 8 Rational Numbers)",
        "author": "DSERT Karnataka / KTBS Textbook Committee",
        "language": "Kannada", "language_code": "kn", "state_name": "Karnataka",
        "board": "DSERT / KTBS Karnataka", "grade": "Class 8", "subject": "Mathematics",
        "resource_type": "Textbook",
        "keywords": "kannada, dsert, karnataka, maths, rational numbers, ಸಂಖ್ಯಾ ಪದ್ಧತಿ",
        "description": "Karnataka DSERT Class 8 Mathematics Chapter 1 in Kannada explaining natural, whole, integer, and rational numbers with solved exercises.",
        "content_text": (
            "ಅಧ್ಯಾಯ 1: ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳು (Rational Numbers)\n\n"
            "1. ಸ್ವಾಭಾವಿಕ ಸಂಖ್ಯೆಗಳು: 1, 2, 3, 4, ...\n"
            "2. ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳು: 0, 1, 2, 3, ...\n"
            "3. ಪೂರ್ಣಾಂಕಗಳು: ..., -3, -2, -1, 0, 1, 2, 3, ...\n"
            "4. ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳು: p/q ರೂಪದಲ್ಲಿ ಬರೆಯಬಹುದಾದ ಸಂಖ್ಯೆಗಳು (q ≠ 0).\n\n"
            "• ಆವೃತ ಗುಣ, ಪರಿವರ್ತನೀಯ ಗುಣ (a + b = b + a), ಸಹವರ್ತನೀಯ ಗುಣ.\n"
            "• ಸಂಕಲನದ ಅನನ್ಯಾಂಶ = 0 | ಗುಣಾಕಾರದ ಅನನ್ಯಾಂಶ = 1."
        ),
        "source_dataset": "DSERT Karnataka State Syllabus",
    },
    {
        "title": "ವಿಜ್ಞಾನ — ಜೀವಕೋಶದ ರಚನೆ ಮತ್ತು ಕಾರ್ಯಗಳು (Class 8 Cell Structure)",
        "author": "DSERT Karnataka Science Cell",
        "language": "Kannada", "language_code": "kn", "state_name": "Karnataka",
        "board": "DSERT / KTBS Karnataka", "grade": "Class 8", "subject": "Science",
        "resource_type": "Study Guide",
        "keywords": "kannada, science, cell, biology, dsert, ವಿಜ್ಞಾನ, ಜೀವಕೋಶ",
        "description": "Kannada medium Class 8 Science chapter on plant and animal cell organelles for Karnataka government high school students.",
        "content_text": (
            "ಅಧ್ಯಾಯ: ಜೀವಕೋಶ — ರಚನೆ ಮತ್ತು ಕಾರ್ಯಗಳು\n\n"
            "ಜೀವಕೋಶವು ಎಲ್ಲಾ ಜೀವಿಗಳ ಮೂಲಭೂತ ರಚನಾತ್ಮಕ ಮತ್ತು ಕ್ರಿಯಾತ್ಮಕ ಘಟಕವಾಗಿದೆ. 1665ರಲ್ಲಿ ರಾಬರ್ಟ್ ಹುಕ್ ಕಂಡುಹಿಡಿದರು.\n"
            "1. ಕೋಶಪೊರೆ (Cell Membrane)\n2. ಕೋಶಭಿತ್ತಿ (Cell Wall — ಸಸ್ಯಗಳಲ್ಲಿ ಮಾತ್ರ)\n"
            "3. ಕೋಶದ್ರವ್ಯ (Cytoplasm)\n4. ನ್ಯೂಕ್ಲಿಯಸ್ (Nucleus — ನಿಯಂತ್ರಣ ಕೇಂದ್ರ)\n"
            "5. ಮೈಟೋಕಾಂಡ್ರಿಯಾ (Mitochondria — ಜೀವಕೋಶದ ಶಕ್ತಿ ಕೇಂದ್ರ)."
        ),
        "source_dataset": "DSERT Karnataka State Syllabus",
    },
    {
        "title": "ಕಂಪ್ಯೂಟರ್ ವಿಜ್ಞಾನ ಮತ್ತು ಪೈಥಾನ್ ಪರಿಚಯ (Class 9 ICT & Python)",
        "author": "Karnataka Govt ICT Lab Team",
        "language": "Kannada", "language_code": "kn", "state_name": "Karnataka",
        "board": "DSERT / KTBS Karnataka", "grade": "Class 9", "subject": "Computer Science & ICT",
        "resource_type": "Study Guide",
        "keywords": "kannada, python, computer, ict, coding, ಪೈಥಾನ್, ಕಂಪ್ಯೂಟರ್",
        "description": "Technical programming concepts explained in simple Kannada for government school computer labs.",
        "content_text": (
            "ಅಧ್ಯಾಯ: ಕಂಪ್ಯೂಟರ್ ಮೂಲಭೂತಗಳು ಮತ್ತು ಪೈಥಾನ್ ಪ್ರೋಗ್ರಾಮಿಂಗ್\n\n"
            "1. CPU (Central Processing Unit): ಕಂಪ್ಯೂಟರ್‌ನ ಮಿದುಳು.\n"
            "2. RAM (ತಾತ್ಕಾಲಿಕ ಸ್ಮರಣೆ) ಮತ್ತು ROM (ಶಾಶ್ವತ ಸ್ಮರಣೆ).\n"
            "3. ಪೈಥಾನ್ ಉದಾಹರಣೆ:\nname = 'Government School'\nprint('ಸ್ವಾಗತ:', name)"
        ),
        "source_dataset": "DSERT / NCERT ICT Curriculum",
    },

    # --- HINDI (NCERT / UPMSP / RBSE / BSEB) ---
    {
        "title": "विज्ञान — फसल उत्पादन एवं प्रबंध (Class 8 Crop Production)",
        "author": "NCERT / ShikshaEdge Hindi Curriculum",
        "language": "Hindi", "language_code": "hi", "state_name": "Uttar Pradesh",
        "board": "UPMSP / SCERT Uttar Pradesh", "grade": "Class 8", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "hindi, ncert, science, agriculture, kharif, rabi, फसल, विज्ञान",
        "description": "NCERT & UP Board Class 8 Science Chapter 1 in Hindi covering Kharif and Rabi crops, soil preparation, and irrigation.",
        "content_text": (
            "अध्याय 1: फसल उत्पादन एवं प्रबंध\n\n"
            "1. खरीफ फसल: वर्षा ऋतु (जून–सितंबर) — धान, मक्का, सोयाबीन।\n"
            "2. रबी फसल: शीत ऋतु (अक्टूबर–मार्च) — गेहूं, चना, मटर, सरसों।\n"
            "कृषि पद्धतियाँ: जुताई, बुआई, खाद एवं उर्वरक, सिंचाई (ड्रिप एवं छिड़काव तंत्र), कटाई और भंडारण।"
        ),
        "source_dataset": "Kaggle: shikshaedge-ncert-curriculum-dataset",
    },
    {
        "title": "गणित — एक चर वाले रैखिक समीकरण (Class 8 Linear Equations)",
        "author": "NCERT / SCERT Rajasthan & Bihar",
        "language": "Hindi", "language_code": "hi", "state_name": "Rajasthan",
        "board": "RBSE / SCERT Rajasthan", "grade": "Class 8", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "hindi, maths, linear equations, algebra, गणित, समीकरण",
        "description": "Hindi medium Class 8 Mathematics guide on solving linear equations step by step.",
        "content_text": (
            "अध्याय 2: एक चर वाले रैखिक समीकरण\n\n"
            "जिस समीकरण में चर की अधिकतम घात 1 होती है, उसे रैखिक समीकरण कहते हैं (उदा. 2x - 3 = 7 => x = 5)।"
        ),
        "source_dataset": "NCERT / RBSE State Syllabus",
    },
    {
        "title": "सामाजिक विज्ञान — भारतीय संविधान (Class 8 The Indian Constitution)",
        "author": "NCERT Civics Editorial Board",
        "language": "Hindi", "language_code": "hi", "state_name": "Bihar",
        "board": "BSEB / SCERT Bihar", "grade": "Class 8", "subject": "Social Science",
        "resource_type": "Textbook",
        "keywords": "hindi, constitution, civics, fundamental rights, संविधान",
        "description": "Government school Civics chapter in Hindi explaining Preamble, Fundamental Rights, and Parliamentary democracy.",
        "content_text": (
            "अध्याय 1: भारतीय संविधान\n\n"
            "डॉ. भीमराव अंबेडकर को भारतीय संविधान का जनक कहा जाता है। 26 जनवरी 1950 को संविधान लागू हुआ।\n"
            "छह मौलिक अधिकार: समानता, स्वतंत्रता, शोषण के विरुद्ध, धार्मिक स्वतंत्रता, सांस्कृतिक-शैक्षणिक, संवैधानिक उपचार।"
        ),
        "source_dataset": "NCERT / BSEB State Syllabus",
    },

    # --- ENGLISH (NCERT / All States) ---
    {
        "title": "Science — Force, Pressure and Friction (Class 8)",
        "author": "NCERT Textbook Committee",
        "language": "English", "language_code": "en", "state_name": "Delhi",
        "board": "NCERT (Central / KVS / JNV)", "grade": "Class 8", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "english, ncert, physics, force, pressure, friction, science",
        "description": "Complete NCERT Class 8 Physics chapter covering push/pull forces, contact vs non-contact forces, pressure, and friction.",
        "content_text": (
            "Chapter: Force and Pressure\n\n"
            "1. Force: Push or pull acting on an object. SI unit: Newton (N).\n"
            "2. Pressure = Force / Area. SI unit: Pascal (Pa).\n"
            "3. School bags have wide straps to increase area and reduce pressure on shoulders."
        ),
        "source_dataset": "Kaggle: ncert-qa-dataset & NCERT Syllabus",
    },
    {
        "title": "Computer Science — Python Programming & Algorithms (Class 11)",
        "author": "NCERT / CBSE ICT Curriculum",
        "language": "English", "language_code": "en", "state_name": "Karnataka",
        "board": "NCERT (Central / KVS / JNV)", "grade": "Class 11", "subject": "Computer Science & ICT",
        "resource_type": "Textbook",
        "keywords": "english, python, algorithms, computer science, programming, ncert",
        "description": "Senior secondary Computer Science module covering problem solving, flowcharts, variables, loops, and functions in Python.",
        "content_text": (
            "Unit: Problem Solving & Python Programming\n\n"
            "1. Algorithm: Step-by-step finite sequence of instructions.\n"
            "2. Data Types: int, float, str, bool, list, tuple, dict.\n"
            "3. Control Flow: if-elif-else, for/while loops."
        ),
        "source_dataset": "NCERT Class 11 Computer Science Syllabus",
    },

    # --- TAMIL (Tamil Nadu SCERT Samacheer Kalvi) ---
    {
        "title": "அறிவியல் — ஒளி மற்றும் ஒலி (Class 8 Light and Sound)",
        "author": "SCERT Tamil Nadu (Samacheer Kalvi)",
        "language": "Tamil", "language_code": "ta", "state_name": "Tamil Nadu",
        "board": "SCERT Tamil Nadu (Samacheer Kalvi)", "grade": "Class 8", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "tamil, samacheer kalvi, science, light, reflection, ஒளி, அறிவியல்",
        "description": "Tamil Nadu Government School Samacheer Kalvi Class 8 Science chapter on laws of reflection, mirrors, and sound waves.",
        "content_text": (
            "அலகு: ஒளியியல் (Light)\n\n"
            "1. படுகோணம் (∠i) = எதிரொளிப்புக் கோணம் (∠r).\n"
            "2. குழி ஆடி (Concave Mirror): பல் மருத்துவர்கள் மற்றும் வாகன முகப்பு விளக்குகளில் பயன்படுகிறது.\n"
            "3. குவி ஆடி (Convex Mirror): வாகனங்களின் பின்னோக்கு கண்ணாடியில் பயன்படுகிறது."
        ),
        "source_dataset": "TN SCERT Samacheer Kalvi Syllabus",
    },
    {
        "title": "கணிதம் — அளவியல் மற்றும் வடிவியல் (Class 9 Mensuration & Geometry)",
        "author": "TN Textbook & Educational Services Corp",
        "language": "Tamil", "language_code": "ta", "state_name": "Tamil Nadu",
        "board": "SCERT Tamil Nadu (Samacheer Kalvi)", "grade": "Class 9", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "tamil, maths, geometry, mensuration, area, கணிதம்",
        "description": "Samacheer Kalvi Class 9 Mathematics study material in Tamil covering area, perimeter, and Pythagoras theorem.",
        "content_text": (
            "அலகு: அளவியல் (Mensuration)\n\n"
            "1. வட்டத்தின் பரப்பளவு = πr², சுற்றளவு = 2πr\n"
            "2. பிதாகரஸ் தேற்றம்: c² = a² + b²"
        ),
        "source_dataset": "TN SCERT Samacheer Kalvi Syllabus",
    },

    # --- TELUGU (AP & Telangana SCERT) ---
    {
        "title": "జీవశాస్త్రం — కిరణజన్య సంయోగక్రియ (Class 10 Photosynthesis)",
        "author": "SCERT Telangana & Andhra Pradesh",
        "language": "Telugu", "language_code": "te", "state_name": "Telangana",
        "board": "SCERT Telangana", "grade": "Class 10", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "telugu, biology, photosynthesis, scert, telangana, జీవశాస్త్రం",
        "description": "Telangana & AP SCERT Class 10 Biological Science chapter on autotrophic nutrition and photosynthesis in Telugu.",
        "content_text": (
            "అధ్యాయం 1: పోషణ — ఆహార సరఫరా వ్యవస్థ\n\n"
            "సమీకరణం: 6CO₂ + 12H₂O --(సూర్యరశ్మి / పత్రహరితం)--> C₆H₁₂O₆ + 6O₂ + 6H₂O\n"
            "పత్రహరితం (Chlorophyll) ఆకులలో ఉండే ఆకుపచ్చ వర్ణద్రవ్యం."
        ),
        "source_dataset": "SCERT Telangana & AP Syllabus",
    },
    {
        "title": "గణితం — వాస్తవ సంఖ్యలు మరియు సమితులు (Class 10 Real Numbers)",
        "author": "SCERT Andhra Pradesh",
        "language": "Telugu", "language_code": "te", "state_name": "Andhra Pradesh",
        "board": "SCERT Andhra Pradesh", "grade": "Class 10", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "telugu, maths, sets, real numbers, ap scert, గణితం",
        "description": "AP SCERT Class 10 Mathematics guide in Telugu on Euclid's division lemma, HCF, LCM, and set operations.",
        "content_text": (
            "అధ్యాయం: వాస్తవ సంఖ్యలు (Real Numbers)\n\n"
            "యూక్లిడ్ భాగహార న్యాయం: a = bq + r, 0 ≤ r < b.\n"
            "కరణీయ సంఖ్యలు (Irrational): √2, √3, π."
        ),
        "source_dataset": "SCERT Andhra Pradesh Syllabus",
    },
]


VIDEOS_SEED = [
    {
        "title": "ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳು — Rational Numbers Visual Lesson",
        "instructor": "Prof. Kavitha Rao (DSERT e-Vidya)",
        "language": "Kannada", "language_code": "kn", "state_name": "Karnataka",
        "board": "DSERT / KTBS Karnataka", "grade": "Class 8", "subject": "Mathematics",
        "duration_minutes": 14,
        "keywords": "kannada, rational numbers, maths, dsert, video",
        "description": "Interactive Kannada video lesson explaining number line representation and properties of rational numbers for Class 8 Karnataka government schools.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳು (Rational Numbers)", "bullets": ["p/q ರೂಪದಲ್ಲಿ ಬರೆಯಬಹುದಾದ ಸಂಖ್ಯೆಗಳು (q ≠ 0)", "ಉದಾಹರಣೆ: 1/2, -3/4, 5, 0"], "formula": "Q = { p/q | p, q ∈ Z, q ≠ 0 }", "narration": "ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳನ್ನು p ಬೈ q ರೂಪದಲ್ಲಿ ಬರೆಯಲಾಗುತ್ತದೆ."},
            {"heading": "ಸಂಖ್ಯಾ ರೇಖೆಯ ಮೇಲೆ ನಿರೂಪಣೆ", "bullets": ["0 ಮತ್ತು 1 ರ ನಡುವೆ 1/2 ಮಧ್ಯದಲ್ಲಿ ಇರುತ್ತದೆ", "ಋಣ ಸಂಖ್ಯೆಗಳು 0 ಯ ಎಡಭಾಗದಲ್ಲಿ ಇರುತ್ತವೆ"], "formula": "-1  <--  -1/2  --  0  --  1/2  -->  1", "narration": "ಸಂಖ್ಯಾ ರೇಖೆಯ ಮೇಲೆ ಧನ ಮತ್ತು ಋಣ ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳನ್ನು ಸುಲಭವಾಗಿ ಗುರುತಿಸಬಹುದು."},
        ],
    },
    {
        "title": "पौधों में पोषण और फसल प्रबंधन (Plant Nutrition & Crop Science)",
        "instructor": "डॉ. राकेश शर्मा (PM e-Vidya NCERT)",
        "language": "Hindi", "language_code": "hi", "state_name": "Uttar Pradesh",
        "board": "UPMSP / SCERT Uttar Pradesh", "grade": "Class 8", "subject": "Science",
        "duration_minutes": 16,
        "keywords": "hindi, ncert, science, crops, photosynthesis, video",
        "description": "Hindi NCERT Science visual lesson covering photosynthesis, Kharif/Rabi crops, and modern drip irrigation.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "फसल और उसके प्रकार", "bullets": ["खरीफ फसल (जून–सितंबर): धान, मक्का", "रबी फसल (अक्टूबर–मार्च): गेहूं, चना, सरसों"], "formula": "मिट्टी → बुआई → सिंचाई → कटाई", "narration": "भारत में मौसम के अनुसार खरीफ और रबी की मुख्य फसलें उगाई जाती हैं।"},
            {"heading": "प्रकाश संश्लेषण (Photosynthesis)", "bullets": ["पत्ते पौधों की खाद्य फैक्ट्री हैं", "क्लोरोफिल सूर्य के प्रकाश को अवशोषित करता है"], "formula": "6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂", "narration": "हरे पौधे सूर्य के प्रकाश में अपना भोजन स्वयं बनाते हैं।"},
        ],
    },
    {
        "title": "Force, Pressure & Newton's Laws Explained",
        "instructor": "Ananya Iyer (NCERT DIKSHA Studio)",
        "language": "English", "language_code": "en", "state_name": "Delhi",
        "board": "NCERT (Central / KVS / JNV)", "grade": "Class 8", "subject": "Science",
        "duration_minutes": 15,
        "keywords": "english, force, pressure, physics, ncert, video",
        "description": "Visual science lesson demonstrating contact/non-contact forces, Pascal's unit, and atmospheric pressure experiments.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "What is Force?", "bullets": ["A push or pull resulting from interaction between two objects", "Force has both magnitude and direction"], "formula": "SI Unit: Newton (N)", "narration": "Force can change the state of motion or the shape of an object."},
            {"heading": "Pressure = Force / Area", "bullets": ["Smaller contact area produces greater pressure", "Why school bag straps are wide and knife edges are sharp"], "formula": "P = F / A (Unit: Pascal)", "narration": "Pressure increases when the same force acts on a smaller surface area."},
        ],
    },
    {
        "title": "ஒளியின் எதிரொளிப்பு — Laws of Reflection (Samacheer Kalvi)",
        "instructor": "செல்வி மீனாட்சி (SCERT TN Kalvi TV)",
        "language": "Tamil", "language_code": "ta", "state_name": "Tamil Nadu",
        "board": "SCERT Tamil Nadu (Samacheer Kalvi)", "grade": "Class 8", "subject": "Science",
        "duration_minutes": 12,
        "keywords": "tamil, light, reflection, samacheer kalvi, video",
        "description": "Tamil Nadu Kalvi TV style interactive science lesson on light reflection and spherical mirrors.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "ஒளி எதிரொளிப்பு (Reflection of Light)", "bullets": ["படுகோணம் = எதிரொளிப்புக் கோணம்", "சமதள ஆடியில் தோன்றும் பிம்பம் மாய பிம்பம்"], "formula": "∠i = ∠r", "narration": "ஒளி ஒரு பளபளப்பான தளத்தில் பட்டுத் திரும்புவதே எதிரொளிப்பு ஆகும்."},
        ],
    },
    {
        "title": "కిరణజన్య సంయోగక్రియ — Photosynthesis Lab Demo",
        "instructor": "శ్రీనివాస్ రావు (T-SAT SCERT)",
        "language": "Telugu", "language_code": "te", "state_name": "Telangana",
        "board": "SCERT Telangana", "grade": "Class 10", "subject": "Science",
        "duration_minutes": 13,
        "keywords": "telugu, photosynthesis, biology, scert, video",
        "description": "Telugu biological science lesson demonstrating oxygen release in Hydrilla experiment and starch test.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "కిరణజన్య సంయోగక్రియ సమీకరణం", "bullets": ["క్లోరోప్లాస్ట్‌లో కాంతి చర్య మరియు నిష్కాంతి చర్య జరుగుతాయి", "అయోడిన్ పరీక్ష ద్వారా పిండి పదార్థం నిర్ధారించబడుతుంది"], "formula": "6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂ + 6H₂O", "narration": "మొక్కలు సూర్యరశ్మి సహాయంతో ఆహారాన్ని తయారు చేసుకుంటాయి."},
        ],
    },
]


QUIZZES_SEED = [
    {
        "title": "Karnataka DSERT Class 8 — ವಿಜ್ಞಾನ ಮತ್ತು ಗಣಿತ (Kannada)",
        "language": "Kannada", "language_code": "kn", "state_name": "Karnataka",
        "board": "DSERT / KTBS Karnataka", "grade": "Class 8", "subject": "Science",
        "description": "Kannada medium government syllabus MCQ quiz on Cell Biology and Rational Numbers.",
        "source_dataset": "DSERT Karnataka Question Bank",
        "questions": [
            ("ಜೀವಕೋಶದ ಶಕ್ತಿ ಕೇಂದ್ರ (Powerhouse of the Cell) ಎಂದು ಯಾವುದನ್ನು ಕರೆಯುತ್ತಾರೆ?", "ನ್ಯೂಕ್ಲಿಯಸ್", "ಮೈಟೋಕಾಂಡ್ರಿಯಾ", "ರೈಬೋಸೋಮ್", "ಕೋಶಭಿತ್ತಿ", "B", "ಮೈಟೋಕಾಂಡ್ರಿಯಾ ಕೋಶೀಯ ಉಸಿರಾಟದ ಮೂಲಕ ATP ಶಕ್ತಿಯನ್ನು ಉತ್ಪಾದಿಸುತ್ತದೆ."),
            ("1665ರಲ್ಲಿ ಜೀವಕೋಶವನ್ನು (Cell) ಕಂಡುಹಿಡಿದ ವಿಜ್ಞಾನಿ ಯಾರು?", "ನ್ಯೂಟನ್", "ರಾಬರ್ಟ್ ಹುಕ್", "ಐನ್‌ಸ್ಟೈನ್", "ಗೆಲಿಲಿಯೋ", "B", "ರಾಬರ್ಟ್ ಹುಕ್ ಕಾರ್ಕ್ ತುಂಡಿನಲ್ಲಿ ಜೀವಕೋಶಗಳನ್ನು ಗಮನಿಸಿದರು."),
            ("ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳ ಸಂಕಲನದ ಅನನ್ಯಾಂಶ (Additive Identity) ಯಾವುದು?", "1", "-1", "0", "10", "C", "ಯಾವುದೇ ಸಂಖ್ಯೆಗೆ 0 ಸೇರಿಸಿದರೆ ಅದೇ ಸಂಖ್ಯೆ ದೊರೆಯುತ್ತದೆ (a + 0 = a)."),
        ],
    },
    {
        "title": "NCERT / UPMSP Class 8 — विज्ञान एवं संविधान प्रश्नोत्तरी (Hindi)",
        "language": "Hindi", "language_code": "hi", "state_name": "Uttar Pradesh",
        "board": "UPMSP / SCERT Uttar Pradesh", "grade": "Class 8", "subject": "Science",
        "description": "Hindi NCERT quiz covering Crop Production and Indian Constitution.",
        "source_dataset": "Kaggle: shikshaedge-ncert-curriculum-dataset & NCERT",
        "questions": [
            ("खरीफ की फसल किस मौसम में बोई जाती है?", "शीत ऋतु", "वर्षा ऋतु", "ग्रीष्म ऋतु", "बसंत ऋतु", "B", "खरीफ फसलें जैसे धान और मक्का जून से सितंबर के बीच वर्षा ऋतु में बोई जाती हैं।"),
            ("भारतीय संविधान के जनक के रूप में किसे जाना जाता है?", "महात्मा गांधी", "डॉ. भीमराव अंबेडकर", "सरदार पटेल", "जवाहरलाल नेहरू", "B", "डॉ. भीमराव अंबेडकर प्रारूप समिति के अध्यक्ष थे।"),
            ("रबी फसल का सही उदाहरण कौन-सा है?", "धान और मक्का", "गेहूं और चना", "सोयाबीन", "कपास", "B", "गेहूं, चना और सरसों शीत ऋतु में बोई जाने वाली रबी फसलें हैं।"),
        ],
    },
    {
        "title": "NCERT Class 8 & 10 — Science & ICT Quiz (English)",
        "language": "English", "language_code": "en", "state_name": "Delhi",
        "board": "NCERT (Central / KVS / JNV)", "grade": "Class 8", "subject": "Science",
        "description": "English NCERT quiz covering Physics (Force & Pressure) and Computer Fundamentals.",
        "source_dataset": "Kaggle: ncert-qa-dataset",
        "questions": [
            ("What is the SI unit of Pressure?", "Newton", "Joule", "Pascal", "Watt", "C", "Pressure = Force / Area, measured in N/m² or Pascal (Pa)."),
            ("Which component is called the brain of the computer?", "RAM", "Hard Disk", "CPU", "Monitor", "C", "The Central Processing Unit (CPU) executes all arithmetic, logical, and control instructions."),
            ("Why do school bags have wide straps?", "To increase pressure", "To reduce pressure by increasing area", "To decrease mass", "To increase friction", "B", "Wider straps distribute the weight over a larger shoulder area, reducing pressure."),
        ],
    },
    {
        "title": "Samacheer Kalvi Class 8 — அறிவியல் வினாடி வினா (Tamil)",
        "language": "Tamil", "language_code": "ta", "state_name": "Tamil Nadu",
        "board": "SCERT Tamil Nadu (Samacheer Kalvi)", "grade": "Class 8", "subject": "Science",
        "description": "Tamil Nadu SCERT Samacheer Kalvi Science quiz on Light and Mirrors.",
        "source_dataset": "TN SCERT Samacheer Kalvi Question Bank",
        "questions": [
            ("வாகனங்களின் பின்னோக்கு கண்ணாடியாகப் பயன்படும் ஆடி எது?", "குழி ஆடி", "குவி ஆடி", "சமதள ஆடி", "முப்பட்டகம்", "B", "குவி ஆடி பரந்த பார்வைப் புலத்தைத் தருவதால் வாகனங்களில் பயன்படுகிறது."),
            ("ஒளி எதிரொளிப்பு விதிப்படி படுகோணமும் எதிரொளிப்புக் கோணமும்:", "சமமாக இருக்கும்", "இரு மடங்காகும்", "பாதியாகும்", "சுழியாகும்", "A", "படுகோணம் ∠i = எதிரொளிப்புக் கோணம் ∠r."),
        ],
    },
    {
        "title": "SCERT Telangana Class 10 — జీవశాస్త్రం క్విజ్ (Telugu)",
        "language": "Telugu", "language_code": "te", "state_name": "Telangana",
        "board": "SCERT Telangana", "grade": "Class 10", "subject": "Science",
        "description": "Telugu medium Class 10 Biology MCQ quiz on Photosynthesis and Nutrition.",
        "source_dataset": "SCERT Telangana Question Bank",
        "questions": [
            ("కిరణజన్య సంయోగక్రియలో మొక్కలు విడుదల చేసే వాయువు ఏది?", "కార్బన్ డయాక్సైడ్", "ఆక్సిజన్", "నైట్రోజన్", "హైడ్రోజన్", "B", "మొక్కలు కాంతి సమక్షంలో ఆహారం తయారు చేస్తూ ఆక్సిజన్‌ను విడుదల చేస్తాయి."),
            ("పిండి పదార్థం (Starch) ఉనికిని నిర్ధారించే పరీక్ష ఏది?", "బెనెడిక్ట్ పరీక్ష", "అయోడిన్ పరీక్ష", "బైయూరెట్ పరీక్ష", "లిట్మస్ పరీక్ష", "B", "అయోడిన్ ద్రావణం పిండి పదార్థంతో నీలం-నలుపు రంగులోకి మారుతుంది."),
        ],
    },
]

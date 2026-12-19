"""Official State Government Syllabus Board mappings and 12-language NCERT/SCERT curriculum data."""

STATE_BOARD_MAP = {
    "Andaman and Nicobar Islands": ("NCERT-AN", "NCERT / Directorate of Education A&N", "English", ["en", "hi", "ta", "bn", "te"], "Follows CBSE/NCERT government syllabus with multilingual medium support in English, Hindi, Tamil, Bengali, and Telugu."),
    "Andhra Pradesh": ("SCERT-AP", "SCERT Andhra Pradesh (BSEAP)", "Telugu", ["te", "en", "hi", "ur"], "AP SCERT & NCERT-aligned bilingual textbooks in Telugu and English medium for Classes 1 to 12."),
    "Arunachal Pradesh": ("NCERT-AR", "Directorate of School Education / NCERT", "English", ["en", "hi"], "NCERT/CBSE government syllabus adopted across state government schools from Class 1 to 12."),
    "Assam": ("SCERT-AS", "SCERT Assam / SEBA & AHSEC", "English", ["en", "bn", "hi"], "Assam State Government syllabus aligned with NCERT for Science and Mathematics, with regional language mediums."),
    "Bihar": ("SCERT-BR", "SCERT Bihar / BSEB", "Hindi", ["hi", "en", "ur"], "Bihar State Textbook Publishing Corporation (BSTBPC) & SCERT syllabus in Hindi, Urdu, and English medium."),
    "Chandigarh": ("SCERT-CH", "SCERT Chandigarh / NCERT", "English", ["en", "hi", "pa"], "NCERT curriculum implemented across Chandigarh Government Model Schools in English, Hindi, and Punjabi."),
    "Chhattisgarh": ("SCERT-CG", "SCERT Chhattisgarh / CGBSE", "Hindi", ["hi", "en"], "Chhattisgarh State Board & NCERT-aligned textbooks in Hindi and English medium for Classes 1 to 12."),
    "Dadra and Nagar Haveli and Daman and Diu": ("GCERT-DD", "GCERT / MSBSHSE & NCERT", "Gujarati", ["gu", "hi", "mr", "en"], "Government schools follow Gujarat/Maharashtra/NCERT syllabi in Gujarati, Marathi, Hindi, and English."),
    "Delhi": ("SCERT-DL", "SCERT Delhi / DoE & NCERT", "Hindi", ["hi", "en", "ur", "pa"], "Delhi Government Schools follow NCERT textbooks enriched with SCERT Delhi Happiness, Deshbhakti, and Mission Buniyaad curricula."),
    "Goa": ("SCERT-GA", "SCERT Goa / GBSHSE", "English", ["en", "mr", "hi"], "Goa Board & SCERT syllabus using NCERT Science/Math and Konkani/Marathi/English language textbooks."),
    "Gujarat": ("GCERT-GJ", "GCERT / GSEB Gujarat", "Gujarati", ["gu", "en", "hi"], "Gujarat Council of Educational Research & Training (GCERT) textbooks integrated with NCERT standards for Classes 1 to 12."),
    "Haryana": ("SCERT-HR", "SCERT Haryana / HBSE", "Hindi", ["hi", "en", "pa"], "Haryana Board of School Education (HBSE) government syllabus following NCERT Science, Math, and Social Science."),
    "Himachal Pradesh": ("SCERT-HP", "SCERT Solan / HPBOSE", "Hindi", ["hi", "en"], "Himachal Pradesh Board of School Education (HPBOSE) NCERT-aligned textbooks in Hindi and English."),
    "Jammu and Kashmir": ("JKBOSE-JK", "JKBOSE / SCERT Jammu & Kashmir", "Urdu", ["ur", "en", "hi"], "JKBOSE & SCERT J&K unified curriculum merged with NCERT standards in English, Urdu, and Hindi medium."),
    "Jharkhand": ("JCERT-JH", "JCERT / JAC Jharkhand", "Hindi", ["hi", "en", "bn", "or", "ur"], "Jharkhand Council of Educational Research & Training (JCERT) NCERT-based syllabus across Hindi, Bengali, Odia, and Urdu."),
    "Karnataka": ("DSERT-KA", "DSERT Karnataka / KTBS & KSEAB", "Kannada", ["kn", "en", "hi", "ur", "ta", "te", "mr"], "Department of State Educational Research and Training (DSERT) & KTBS textbooks in Kannada, English, Hindi, Urdu, Tamil, Telugu, and Marathi."),
    "Kerala": ("SCERT-KL", "SCERT Kerala / Samagra", "Malayalam", ["ml", "en", "ta", "kn"], "SCERT Kerala Samagra syllabus with Kerala Reader textbooks in Malayalam, English, Tamil, and Kannada medium."),
    "Ladakh": ("NCERT-LA", "DIET / JKBOSE & NCERT Ladakh", "Urdu", ["en", "hi", "ur"], "NCERT/CBSE syllabus adopted across Ladakh government schools with regional language enrichment."),
    "Lakshadweep": ("SCERT-LD", "SCERT Kerala / NCERT Lakshadweep", "Malayalam", ["ml", "en"], "Kerala SCERT & NCERT curriculum taught in Malayalam and English medium across Lakshadweep government schools."),
    "Madhya Pradesh": ("SCERT-MP", "Rajya Shiksha Kendra / MPBSE", "Hindi", ["hi", "en", "ur"], "MP Board (MPBSE) & Rajya Shiksha Kendra syllabus aligned with NCERT textbooks in Hindi and English."),
    "Maharashtra": ("SCERT-MH", "SCERT Maharashtra / Balbharati (MSBSHSE)", "Marathi", ["mr", "en", "hi", "ur", "kn", "gu", "te"], "Maharashtra State Bureau of Textbook Production (Balbharati) & SCERT syllabus across Marathi, English, Hindi, Urdu, and Kannada mediums."),
    "Manipur": ("SCERT-MN", "SCERT Manipur / BOSEM & COHSEM", "English", ["en", "hi"], "Board of Secondary Education Manipur (BOSEM) NCERT-aligned government syllabus."),
    "Meghalaya": ("SCERT-ML", "DERT Meghalaya / MBOSE", "English", ["en", "hi"], "MBOSE & DERT Meghalaya government school syllabus aligned with NCERT frameworks."),
    "Mizoram": ("SCERT-MZ", "SCERT Mizoram / MBSE", "English", ["en", "hi"], "Mizoram Board of School Education (MBSE) & SCERT syllabus following NCERT standards."),
    "Nagaland": ("SCERT-NL", "SCERT Nagaland / NBSE", "English", ["en", "hi"], "Nagaland Board of School Education (NBSE) NCERT-aligned curriculum in English medium."),
    "Odisha": ("OSEPA-OD", "SCERT Odisha / BSE Odisha (OSEPA)", "Odia", ["or", "en", "hi"], "Odisha School Education Programme Authority (OSEPA) & BSE Odisha textbooks in Odia and English medium."),
    "Puducherry": ("SCERT-PY", "SCERT Tamil Nadu / Puducherry DoE", "Tamil", ["ta", "en", "te", "ml"], "Follows Tamil Nadu Samacheer Kalvi, Kerala SCERT (Mahe), and AP SCERT (Yanam) government syllabi."),
    "Punjab": ("PSEB-PB", "PSEB / SCERT Punjab", "Punjabi", ["pa", "en", "hi"], "Punjab School Education Board (PSEB) & SCERT Punjab textbooks in Punjabi, English, and Hindi."),
    "Rajasthan": ("RSCERT-RJ", "RSCERT / RBSE Rajasthan", "Hindi", ["hi", "en"], "Rajasthan State Council of Educational Research & Training (RSCERT) & RBSE NCERT-based textbooks."),
    "Sikkim": ("SCERT-SK", "SCERT Sikkim / NCERT", "English", ["en", "hi"], "Sikkim SCERT & NCERT curriculum across all government primary and senior secondary schools."),
    "Tamil Nadu": ("SCERT-TN", "SCERT Tamil Nadu (Samacheer Kalvi)", "Tamil", ["ta", "en", "te", "kn", "ml", "ur"], "Tamil Nadu State Council of Educational Research and Training (Samacheer Kalvi) uniform government school syllabus."),
    "Telangana": ("SCERT-TG", "SCERT Telangana / BSE Telangana", "Telugu", ["te", "en", "ur", "hi"], "SCERT Telangana textbooks in Telugu, English, Urdu, and Hindi mediums for Classes 1 to 12."),
    "Tripura": ("SCERT-TR", "SCERT Tripura / TBSE", "Bengali", ["bn", "en", "hi"], "Tripura Board of Secondary Education (TBSE) & SCERT NCERT-aligned textbooks in Bengali and English."),
    "Uttar Pradesh": ("SCERT-UP", "SCERT Uttar Pradesh / UPMSP", "Hindi", ["hi", "en", "ur"], "Uttar Pradesh Madhyamik Shiksha Parishad (UPMSP) & Basic Shiksha Parishad NCERT-aligned textbooks."),
    "Uttarakhand": ("SCERT-UK", "SCERT Uttarakhand / UBSE", "Hindi", ["hi", "en"], "Uttarakhand Board of School Education (UBSE) & SCERT NCERT-based government syllabus."),
    "West Bengal": ("SCERT-WB", "SCERT West Bengal / WBBSE & WBCHSE", "Bengali", ["bn", "en", "hi", "ur"], "West Bengal Board of Secondary Education (WBBSE) textbooks including Ganit Prabha and Paribesh O Bigyan."),
}


BOOKS_SEED = [
    # --- KANNADA (Karnataka DSERT / KTBS) ---
    {
        "title": "ಗಣಿತ — ಅಧ್ಯಾಯ 1: ಸಂಖ್ಯಾ ಪದ್ಧತಿ (Mathematics: Number Systems)",
        "author": "DSERT Karnataka / KTBS Textbook Committee",
        "language": "Kannada", "language_code": "kn", "state_name": "Karnataka",
        "board": "DSERT / KTBS Karnataka", "grade": "Class 8", "subject": "Mathematics",
        "resource_type": "Textbook",
        "keywords": "kannada, dsert, karnataka, maths, rational numbers, ಸಂಖ್ಯಾ ಪದ್ಧತಿ, number system",
        "description": "Karnataka DSERT Class 8 Mathematics Chapter 1 in Kannada explaining natural, whole, integer, and rational numbers with solved government-syllabus exercises.",
        "content_text": (
            "ಅಧ್ಯಾಯ 1: ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳು (Rational Numbers)\n\n"
            "1. ಸ್ವಾಭಾವಿಕ ಸಂಖ್ಯೆಗಳು (Natural Numbers): 1, 2, 3, 4, ... ಇವುಗಳನ್ನು ಎಣಿಕೆಯ ಸಂಖ್ಯೆಗಳು ಎನ್ನುತ್ತಾರೆ.\n"
            "2. ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳು (Whole Numbers): 0, 1, 2, 3, ... ಸೊನ್ನೆಯನ್ನು ಸೇರಿಸಿದಾಗ ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳು ದೊರೆಯುತ್ತವೆ.\n"
            "3. ಪೂರ್ಣಾಂಕಗಳು (Integers): ..., -3, -2, -1, 0, 1, 2, 3, ...\n"
            "4. ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳು (Rational Numbers): p/q ರೂಪದಲ್ಲಿ ಬರೆಯಬಹುದಾದ ಸಂಖ್ಯೆಗಳು, ಇಲ್ಲಿ p ಮತ್ತು q ಪೂರ್ಣಾಂಕಗಳು ಹಾಗೂ q ≠ 0.\n\n"
            "ಮುಖ್ಯ ಗುಣಲಕ್ಷಣಗಳು:\n"
            "• ಆವೃತ ಗುಣ (Closure Property): ಎರಡು ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳ ಮೊತ್ತ, ವ್ಯತ್ಯಾಸ ಮತ್ತು ಗುಣಲಬ್ಧ ಯಾವಾಗಲೂ ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಯಾಗಿರುತ್ತದೆ.\n"
            "• ಪರಿವರ್ತನೀಯ ಗುಣ (Commutative Property): a + b = b + a ಮತ್ತು a × b = b × a.\n"
            "• ಸಹವರ್ತನೀಯ ಗುಣ (Associative Property): (a + b) + c = a + (b + c).\n\n"
            "ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳು:\n"
            "ಪ್ರಶ್ನೆ 1: 3/5 ಮತ್ತು 2/5 ರ ಮೊತ್ತವನ್ನು ಕಂಡುಹಿಡಿಯಿರಿ. ಉತ್ತರ: (3+2)/5 = 5/5 = 1.\n"
            "ಪ್ರಶ್ನೆ 2: ಸಂಕಲನದ ಅನನ್ಯಾಂಶ (Additive Identity) ಯಾವುದು? ಉತ್ತರ: 0."
        ),
        "source_dataset": "DSERT Karnataka State Syllabus",
    },
    {
        "title": "ವಿಜ್ಞಾನ — ಜೀವಕೋಶದ ರಚನೆ ಮತ್ತು ಕಾರ್ಯಗಳು (Cell Structure & Functions)",
        "author": "DSERT Karnataka Science Cell",
        "language": "Kannada", "language_code": "kn", "state_name": "Karnataka",
        "board": "DSERT / KTBS Karnataka", "grade": "Class 8", "subject": "Science",
        "resource_type": "Study Guide",
        "keywords": "kannada, science, cell, biology, dsert, ವಿಜ್ಞಾನ, ಜೀವಕೋಶ",
        "description": "Kannada medium Class 8 Science chapter on plant and animal cell organelles, prepared for Karnataka government high school students.",
        "content_text": (
            "ಅಧ್ಯಾಯ: ಜೀವಕೋಶ — ರಚನೆ ಮತ್ತು ಕಾರ್ಯಗಳು\n\n"
            "ಜೀವಕೋಶವು ಎಲ್ಲಾ ಜೀವಿಗಳ ಮೂಲಭೂತ ರಚನಾತ್ಮಕ ಮತ್ತು ಕ್ರಿಯಾತ್ಮಕ ಘಟಕವಾಗಿದೆ. 1665ರಲ್ಲಿ ರಾಬರ್ಟ್ ಹುಕ್ ಜೀವಕೋಶವನ್ನು ಕಂಡುಹಿಡಿದರು.\n\n"
            "ಪ್ರಮುಖ ಭಾಗಗಳು:\n"
            "1. ಕೋಶಪೊರೆ (Cell Membrane): ಜೀವಕೋಶದ ಒಳಗೆ ಮತ್ತು ಹೊರಗೆ ವಸ್ತುಗಳ ಚಲನೆಯನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ.\n"
            "2. ಕೋಶಭಿತ್ತಿ (Cell Wall): ಸಸ್ಯ ಜೀವಕೋಶಗಳಲ್ಲಿ ಮಾತ್ರ ಕಂಡುಬರುವ ರಕ್ಷಣಾ ಕವಚ.\n"
            "3. ಕೋಶದ್ರವ್ಯ (Cytoplasm): ಕೋಶಪೊರೆ ಮತ್ತು ನ್ಯೂಕ್ಲಿಯಸ್ ನಡುವೆ ಇರುವ ಜೆಲ್ಲಿಯಂತಹ ವಸ್ತು.\n"
            "4. ನ್ಯೂಕ್ಲಿಯಸ್ (Nucleus): ಜೀವಕೋಶದ ನಿಯಂತ್ರಣ ಕೇಂದ್ರ; ಇದರಲ್ಲಿ ವರ್ಣತಂತುಗಳು (Chromosomes) ಇರುತ್ತವೆ.\n"
            "5. ಮೈಟೋಕಾಂಡ್ರಿಯಾ (Mitochondria): ಜೀವಕೋಶದ ಶಕ್ತಿ ಕೇಂದ್ರ (Powerhouse of the Cell)."
        ),
        "source_dataset": "DSERT Karnataka State Syllabus",
    },
    {
        "title": "ಕಂಪ್ಯೂಟರ್ ವಿಜ್ಞಾನ ಮತ್ತು ಪೈಥಾನ್ ಪರಿಚಯ (ICT & Python Basics)",
        "author": "Karnataka Govt ICT Lab Team",
        "language": "Kannada", "language_code": "kn", "state_name": "Karnataka",
        "board": "DSERT / KTBS Karnataka", "grade": "Class 9", "subject": "Computer Science & ICT",
        "resource_type": "Translated E-Book",
        "keywords": "kannada, python, computer, ict, coding, ಪೈಥಾನ್, ಕಂಪ್ಯೂಟರ್",
        "description": "Technical programming concepts translated into simple Kannada for government school computer labs.",
        "content_text": (
            "ಅಧ್ಯಾಯ: ಕಂಪ್ಯೂಟರ್ ಮೂಲಭೂತಗಳು ಮತ್ತು ಪೈಥಾನ್ ಪ್ರೋಗ್ರಾಮಿಂಗ್\n\n"
            "1. CPU (Central Processing Unit): ಕಂಪ್ಯೂಟರ್‌ನ ಮಿದುಳು. ಇದು ALU ಮತ್ತು Control Unit ಅನ್ನು ಒಳಗೊಂಡಿದೆ.\n"
            "2. RAM ಮತ್ತು ROM: RAM ತಾತ್ಕಾಲಿಕ ಸ್ಮರಣೆ (Volatile), ROM ಶಾಶ್ವತ ಸ್ಮರಣೆ.\n"
            "3. ಪೈಥಾನ್ (Python): ವಿದ್ಯಾರ್ಥಿಗಳಿಗೆ ಕಲಿಯಲು ಸುಲಭವಾದ ಉನ್ನತ ಮಟ್ಟದ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಭಾಷೆ.\n\n"
            "ಉದಾಹರಣೆ ಕೋಡ್:\n"
            "name = 'Government School'\n"
            "print('ಸ್ವಾಗತ:', name)\n\n"
            "ಚರಾಂಶಗಳು (Variables): ದತ್ತಾಂಶವನ್ನು ಸಂಗ್ರಹಿಸಲು ಬಳಸುವ ಹೆಸರುಗಳು."
        ),
        "source_dataset": "DSERT / NCERT ICT Curriculum",
    },

    # --- HINDI (NCERT / UPMSP / RBSE / MPBSE / BSEB) ---
    {
        "title": "विज्ञान — फसल उत्पादन एवं प्रबंध (Crop Production & Management)",
        "author": "NCERT / ShikshaEdge Hindi Curriculum",
        "language": "Hindi", "language_code": "hi", "state_name": "Uttar Pradesh",
        "board": "UPMSP / SCERT Uttar Pradesh", "grade": "Class 8", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "hindi, ncert, science, agriculture, kharif, rabi, फसल, विज्ञान",
        "description": "NCERT & UP Board Class 8 Science Chapter 1 in Hindi covering Kharif and Rabi crops, soil preparation, irrigation, and harvesting.",
        "content_text": (
            "अध्याय 1: फसल उत्पादन एवं प्रबंध\n\n"
            "जब एक ही किस्म के पौधे किसी स्थान पर बड़े पैमाने पर उगाए जाते हैं, तो इसे फसल कहते हैं।\n"
            "भारत में मुख्य रूप से दो फसल वर्ग हैं:\n"
            "1. खरीफ फसल: वर्षा ऋतु (जून से सितंबर) में बोई जाती है — जैसे धान, मक्का, सोयाबीन, मूंगफली।\n"
            "2. रबी फसल: शीत ऋतु (अक्टूबर से मार्च) में बोई जाती है — जैसे गेहूं, चना, मटर, सरसों।\n\n"
            "कृषि पद्धतियाँ:\n"
            "• मिट्टी तैयार करना (जुताई)\n"
            "• बुआई (बीज बोना)\n"
            "• खाद एवं उर्वरक देना\n"
            "• सिंचाई (ड्रिप तंत्र एवं छिड़काव तंत्र)\n"
            "• खरपतवार से सुरक्षा एवं कटाई व भंडारण।"
        ),
        "source_dataset": "Kaggle: shikshaedge-ncert-curriculum-dataset",
    },
    {
        "title": "गणित — रैखिक समीकरण (Linear Equations in One Variable)",
        "author": "NCERT / SCERT Rajasthan & Bihar",
        "language": "Hindi", "language_code": "hi", "state_name": "Rajasthan",
        "board": "RBSE / SCERT Rajasthan", "grade": "Class 8", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "hindi, maths, linear equations, algebra, गणित, समीकरण",
        "description": "Hindi medium Class 8 Mathematics guide on solving linear equations step by step for state board students.",
        "content_text": (
            "अध्याय 2: एक चर वाले रैखिक समीकरण\n\n"
            "जिस समीकरण में चर की अधिकतम घात 1 होती है, उसे रैखिक समीकरण कहते हैं। उदाहरण: 2x - 3 = 7\n\n"
            "हल करने के नियम:\n"
            "1. बराबर के दोनों पक्षों में समान संख्या जोड़ी या घटाई जा सकती है।\n"
            "2. पक्षांतरण (Transposition): + चिह्न दूसरी तरफ जाकर - बन जाता है और × चिह्न ÷ बन जाता है।\n\n"
            "हल उदाहरण:\n"
            "2x - 3 = 7 => 2x = 7 + 3 => 2x = 10 => x = 5."
        ),
        "source_dataset": "NCERT / RBSE State Syllabus",
    },
    {
        "title": "सामाजिक विज्ञान — भारतीय संविधान (The Indian Constitution)",
        "author": "NCERT Civics Editorial Board",
        "language": "Hindi", "language_code": "hi", "state_name": "Bihar",
        "board": "BSEB / SCERT Bihar", "grade": "Class 8", "subject": "Social Science",
        "resource_type": "Textbook",
        "keywords": "hindi, constitution, civics, fundamental rights, संविधान, नागरिक शास्त्र",
        "description": "Government school Civics chapter in Hindi explaining Preamble, Fundamental Rights, and Parliamentary democracy.",
        "content_text": (
            "अध्याय 1: भारतीय संविधान\n\n"
            "किसी देश को सुचारू रूप से चलाने के लिए नियमों और सिद्धांतों का समूह संविधान कहलाता है।\n"
            "डॉ. भीमराव अंबेडकर को भारतीय संविधान का जनक कहा जाता है। 26 जनवरी 1950 को संविधान लागू हुआ।\n\n"
            "छह मौलिक अधिकार:\n"
            "1. समानता का अधिकार\n"
            "2. स्वतंत्रता का अधिकार\n"
            "3. शोषण के विरुद्ध अधिकार\n"
            "4. धार्मिक स्वतंत्रता का अधिकार\n"
            "5. सांस्कृतिक और शैक्षणिक अधिकार\n"
            "6. संवैधानिक उपचारों का अधिकार।"
        ),
        "source_dataset": "NCERT / BSEB State Syllabus",
    },

    # --- ENGLISH (NCERT / All States) ---
    {
        "title": "Science — Force, Pressure and Friction",
        "author": "NCERT Textbook Committee",
        "language": "English", "language_code": "en", "state_name": "Delhi",
        "board": "NCERT (Central / KVS / JNV)", "grade": "Class 8", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "english, ncert, physics, force, pressure, friction, science",
        "description": "Complete NCERT Class 8 Physics chapter covering push/pull forces, contact vs non-contact forces, atmospheric pressure, and friction.",
        "content_text": (
            "Chapter: Force and Pressure\n\n"
            "1. Force: A push or pull acting on an object is called a force. SI unit is Newton (N).\n"
            "2. Contact Forces: Muscular force and Frictional force.\n"
            "3. Non-Contact Forces: Magnetic force, Electrostatic force, and Gravitational force.\n"
            "4. Pressure: Force acting per unit area (Pressure = Force / Area). SI unit is Pascal (Pa).\n\n"
            "Key Applications in Daily Life:\n"
            "• School bags have wide straps to increase area and reduce pressure on shoulders.\n"
            "• Sharp knives cut easily because smaller area creates higher pressure.\n"
            "• Liquids and gases exert pressure on the walls of their container."
        ),
        "source_dataset": "Kaggle: ncert-qa-dataset & NCERT Syllabus",
    },
    {
        "title": "Environmental Studies (EVS) — From Tasting to Digesting & Super Senses",
        "author": "NCERT Class V EVS Team",
        "language": "English", "language_code": "en", "state_name": "Karnataka",
        "board": "NCERT (Central / KVS / JNV)", "grade": "Class 5", "subject": "Environmental Studies (EVS)",
        "resource_type": "Study Guide",
        "keywords": "english, evs, class 5, looking around, digestion, senses, ncert",
        "description": "Extracted from NCERT Class 5 'Looking Around' EVS curriculum: animal super senses, taste buds, glucose, and food preservation.",
        "content_text": (
            "NCERT Class V EVS — Looking Around\n\n"
            "Chapter 1: Super Senses\n"
            "• Ants leave a scent trail on the ground so other ants follow.\n"
            "• Dogs mark their territory by smell; eagles can see four times farther than humans.\n\n"
            "Chapter 3: From Tasting to Digesting\n"
            "• Chewing rice or chapati slowly makes it taste sweet because saliva breaks starch into sugar.\n"
            "• Glucose is a simple sugar given to patients for instant energy.\n"
            "• Proper nutrition protects children from deficiency diseases."
        ),
        "source_dataset": "Kaggle: environmental-studies-qa-dataset-ncert-class-v",
    },
    {
        "title": "Computer Science — Python Programming & Algorithms",
        "author": "NCERT / CBSE ICT Curriculum",
        "language": "English", "language_code": "en", "state_name": "Maharashtra",
        "board": "NCERT (Central / KVS / JNV)", "grade": "Class 11", "subject": "Computer Science & ICT",
        "resource_type": "Textbook",
        "keywords": "english, python, algorithms, computer science, programming, ncert",
        "description": "Government senior secondary Computer Science module covering problem solving, flowcharts, variables, loops, and functions in Python.",
        "content_text": (
            "Unit: Problem Solving & Python Programming\n\n"
            "1. Algorithm: A step-by-step finite sequence of instructions to solve a problem.\n"
            "2. Data Types in Python: int, float, str, bool, list, tuple, dict.\n"
            "3. Control Flow: if-elif-else conditionals and for/while loops.\n\n"
            "Example — Sum of First N Natural Numbers:\n"
            "n = 10\n"
            "total = sum(range(1, n + 1))\n"
            "print('Sum:', total)"
        ),
        "source_dataset": "NCERT Class 11 Computer Science Syllabus",
    },

    # --- TAMIL (Tamil Nadu SCERT Samacheer Kalvi) ---
    {
        "title": "அறிவியல் — ஒளி மற்றும் ஒலி (Light and Sound)",
        "author": "SCERT Tamil Nadu (Samacheer Kalvi)",
        "language": "Tamil", "language_code": "ta", "state_name": "Tamil Nadu",
        "board": "SCERT Tamil Nadu (Samacheer Kalvi)", "grade": "Class 8", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "tamil, samacheer kalvi, science, light, reflection, ஒளி, அறிவியல்",
        "description": "Tamil Nadu Government School Samacheer Kalvi Class 8 Science chapter on laws of reflection, mirrors, and sound waves.",
        "content_text": (
            "அலகு: ஒளியியல் (Light)\n\n"
            "ஒளி என்பது நேர்க்கோட்டில் செல்லும் ஒரு வகை ஆற்றல் ஆகும்.\n"
            "எதிரொளிப்பு விதிகள் (Laws of Reflection):\n"
            "1. படுகோணம் (Angle of Incidence) = எதிரொளிப்புக் கோணம் (Angle of Reflection).\n"
            "2. படுகதிர், எதிரொளிப்புக் கதிர் மற்றும் செங்குத்துக்கோடு ஆகியவை ஒரே தளத்தில் அமையும்.\n\n"
            "ஆடிகளின் வகைகள்:\n"
            "• சமதள ஆடி (Plane Mirror): நேரான, மாய பிம்பம் உருவாக்கும்.\n"
            "• குழி ஆடி (Concave Mirror): பல் மருத்துவர்கள் மற்றும் வாகன முகப்பு விளக்குகளில் பயன்படுகிறது.\n"
            "• குவி ஆடி (Convex Mirror): வாகனங்களின் பின்னோக்கு கண்ணாடியில் பயன்படுகிறது."
        ),
        "source_dataset": "TN SCERT Samacheer Kalvi Syllabus",
    },
    {
        "title": "கணிதம் — அளவியல் மற்றும் வடிவியல் (Mensuration & Geometry)",
        "author": "TN Textbook & Educational Services Corp",
        "language": "Tamil", "language_code": "ta", "state_name": "Tamil Nadu",
        "board": "SCERT Tamil Nadu (Samacheer Kalvi)", "grade": "Class 9", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "tamil, maths, geometry, mensuration, area, கணிதம்",
        "description": "Samacheer Kalvi Class 9 Mathematics study material in Tamil covering area, perimeter, and Pythagoras theorem.",
        "content_text": (
            "அலகு: அளவியல் (Mensuration)\n\n"
            "முக்கிய சூத்திரங்கள்:\n"
            "1. வட்டத்தின் பரப்பளவு = πr², சுற்றளவு = 2πr\n"
            "2. செவ்வகத்தின் பரப்பளவு = நீளம் × அகலம்\n"
            "3. முக்கோணத்தின் பரப்பளவு = ½ × அடிப்பக்கம் × உயரம்\n\n"
            "பிதாகரஸ் தேற்றம்: ஒரு செங்கோண முக்கோணத்தில் கர்ணத்தின் வர்க்கம் மற்ற இரு பக்கங்களின் வர்க்கங்களின் கூடுதலுக்குச் சமம் (c² = a² + b²)."
        ),
        "source_dataset": "TN SCERT Samacheer Kalvi Syllabus",
    },

    # --- TELUGU (AP & Telangana SCERT) ---
    {
        "title": "జీవశాస్త్రం — కిరణజన్య సంయోగక్రియ (Photosynthesis & Plant Nutrition)",
        "author": "SCERT Telangana & Andhra Pradesh",
        "language": "Telugu", "language_code": "te", "state_name": "Telangana",
        "board": "SCERT Telangana", "grade": "Class 10", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "telugu, biology, photosynthesis, scert, telangana, జీవశాస్త్రం",
        "description": "Telangana & AP SCERT Class 10 Biological Science chapter on autotrophic nutrition and photosynthesis in Telugu.",
        "content_text": (
            "అధ్యాయం 1: పోషణ — ఆహార సరఫరా వ్యవస్థ\n\n"
            "కిరణజన్య సంయోగక్రియ (Photosynthesis): ఆకుపచ్చని మొక్కలు సూర్యరశ్మి సమక్షంలో కార్బన్ డయాక్సైడ్ మరియు నీటిని ఉపయోగించి గ్లూకోజ్ (పిండి పదార్థం) తయారు చేసుకునే ప్రక్రియ.\n\n"
            "సమీకరణం:\n"
            "6CO₂ + 12H₂O  --(సూర్యరశ్మి / పత్రహరితం)-->  C₆H₁₂O₆ + 6O₂ + 6H₂O\n\n"
            "ముఖ్య అంశాలు:\n"
            "• పత్రహరితం (Chlorophyll) ఆకులలో ఉండే ఆకుపచ్చ వర్ణద్రవ్యం.\n"
            "• పత్రరంధ్రాలు (Stomata) వాయువుల మార్పిడికి సహాయపడతాయి."
        ),
        "source_dataset": "SCERT Telangana & AP Syllabus",
    },
    {
        "title": "గణితం — వాస్తవ సంఖ్యలు మరియు సమితులు (Real Numbers & Sets)",
        "author": "SCERT Andhra Pradesh",
        "language": "Telugu", "language_code": "te", "state_name": "Andhra Pradesh",
        "board": "SCERT Andhra Pradesh", "grade": "Class 10", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "telugu, maths, sets, real numbers, ap scert, గణితం",
        "description": "AP SCERT Class 10 Mathematics guide in Telugu on Euclid's division lemma, HCF, LCM, and set operations.",
        "content_text": (
            "అధ్యాయం: వాస్తవ సంఖ్యలు (Real Numbers)\n\n"
            "యూక్లిడ్ భాగహార న్యాయం: a మరియు b అనే రెండు ధన పూర్ణ సంఖ్యలకు a = bq + r, 0 ≤ r < b అయ్యే విధంగా q, r లు ఉంటాయి.\n"
            "• అకరణీయ సంఖ్యలు (Rational): p/q రూపంలో రాయగలవి.\n"
            "• కరణీయ సంఖ్యలు (Irrational): √2, √3, π వంటివి."
        ),
        "source_dataset": "SCERT Andhra Pradesh Syllabus",
    },

    # --- MARATHI (Maharashtra Balbharati / SCERT) ---
    {
        "title": "सामान्य विज्ञान — सजीव सृष्टी व वर्गीकरण (Living World & Classification)",
        "author": "Balbharati / SCERT Maharashtra",
        "language": "Marathi", "language_code": "mr", "state_name": "Maharashtra",
        "board": "SCERT Maharashtra (Balbharati)", "grade": "Class 8", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "marathi, balbharati, maharashtra, science, classification, विज्ञान",
        "description": "Maharashtra State Board Balbharati Class 8 General Science Chapter 1 in Marathi on Whittaker's Five Kingdom classification.",
        "content_text": (
            "प्रकरण १: सजीव सृष्टी व सूक्ष्मजीवांचे वर्गीकरण\n\n"
            "रॉबर्ट व्हिटाकर (१९६९) यांनी सजीवांची पाच सृष्टींमध्ये विभागणी केली:\n"
            "१. मोनेरा (Monera): सर्व प्रकारचे जीवाणू (आदिकेंद्रकी).\n"
            "२. प्रोटिस्टा (Protista): एकपेशीय दृश्यकेंद्रकी सजीव (अमिबा, पॅरामेशिअम).\n"
            "३. कवक (Fungi): परपोषी सजीव (बुरशी, भूछत्र).\n"
            "४. वनस्पती (Plantae): स्वयंपोषी सजीव.\n"
            "५. प्राणी (Animalia): बहुपेशीय परपोषी सजीव."
        ),
        "source_dataset": "Maharashtra Balbharati State Syllabus",
    },
    {
        "title": "इतिहास — भारताचा स्वातंत्र्यलढा (India's Freedom Struggle)",
        "author": "Maharashtra State Bureau of Textbooks",
        "language": "Marathi", "language_code": "mr", "state_name": "Maharashtra",
        "board": "SCERT Maharashtra (Balbharati)", "grade": "Class 8", "subject": "Social Science",
        "resource_type": "Study Guide",
        "keywords": "marathi, history, freedom struggle, maharashtra, इतिहास",
        "description": "Balbharati Class 8 History notes in Marathi covering 1857 revolt, Indian National Congress, and Mahatma Gandhi's movements.",
        "content_text": (
            "प्रकरण: भारताचा स्वातंत्र्यलढा\n\n"
            "• १८५७ चा स्वातंत्र्यलढा: मंगल पांडे, झाशीची राणी लक्ष्मीबाई, तात्या टोपे यांनी ब्रिटिश सत्तेविरुद्ध लढा दिला.\n"
            "• १९२० असहकार चळवळ, १९३० सविनय कायदेभंग (दांडी यात्रा), १९४२ भारत छोडो आंदोलन.\n"
            "• १५ ऑगस्ट १९४७ रोजी भारत स्वतंत्र झाला."
        ),
        "source_dataset": "Maharashtra Balbharati State Syllabus",
    },

    # --- BENGALI (West Bengal WBBSE / SCERT) ---
    {
        "title": "পরিবেশ ও বিজ্ঞান — তাপ, আলো ও তড়িৎ (Heat, Light & Electricity)",
        "author": "WBBSE / SCERT West Bengal",
        "language": "Bengali", "language_code": "bn", "state_name": "West Bengal",
        "board": "WBBSE / SCERT West Bengal", "grade": "Class 8", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "bengali, wbbse, west bengal, science, heat, light, বিজ্ঞান",
        "description": "West Bengal Board of Secondary Education Class 8 Paribesh O Bigyan chapter in Bengali explaining heat transfer and reflection.",
        "content_text": (
            "অধ্যায়: ভৌত পরিবেশ — তাপ ও আলো\n\n"
            "১. তাপ (Heat): তাপ এক প্রকার শক্তি যা বস্তুর উষ্ণতা বৃদ্ধি করে। তাপের SI একক জুল (Joule)।\n"
            "২. তাপ সঞ্চালনের তিনটি পদ্ধতি: পরিবহন (Conduction), পরিচলন (Convection) এবং বিকিরণ (Radiation)।\n"
            "৩. প্রতিফলন: আলো কোনো মসৃণ তলে আপতিত হয়ে ফিরে আসার ঘটনাকে আলোর প্রতিফলন বলে।"
        ),
        "source_dataset": "WBBSE West Bengal State Syllabus",
    },
    {
        "title": "গণিত প্রভা — বীজগণিত ও উৎপাদকে বিশ্লেষণ (Algebra & Factorization)",
        "author": "WBBSE Mathematics Cell",
        "language": "Bengali", "language_code": "bn", "state_name": "West Bengal",
        "board": "WBBSE / SCERT West Bengal", "grade": "Class 8", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "bengali, maths, ganit prabha, algebra, wbbse, গণিত",
        "description": "WBBSE Ganit Prabha Class 8 Algebra identities and factorization guide in Bengali.",
        "content_text": (
            "অধ্যায়: বীজগাণিতিক সূত্রাবলি ও উৎপাদকে বিশ্লেষণ\n\n"
            "প্রয়োজনীয় সূত্রাবলি:\n"
            "• (a + b)² = a² + 2ab + b²\n"
            "• (a - b)² = a² - 2ab + b²\n"
            "• a² - b² = (a + b)(a - b)\n"
            "• (a + b)³ = a³ + 3a²b + 3ab² + b³"
        ),
        "source_dataset": "WBBSE West Bengal State Syllabus",
    },

    # --- MALAYALAM (SCERT Kerala) ---
    {
        "title": "അടിസ്ഥാന ശാസ്ത്രം — പ്രകാശവിസ്മയങ്ങൾ (Wonders of Light)",
        "author": "SCERT Kerala Textbook Committee",
        "language": "Malayalam", "language_code": "ml", "state_name": "Kerala",
        "board": "SCERT Kerala", "grade": "Class 7", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "malayalam, kerala, scert, science, light, prism, ശാസ്ത്രം",
        "description": "SCERT Kerala Class 7 Basic Science chapter in Malayalam covering reflection, refraction, lenses, and rainbow dispersion.",
        "content_text": (
            "അധ്യായം: പ്രകാശവിസ്മയങ്ങൾ\n\n"
            "1. പ്രകാശപ്രതിപതനം (Reflection): മിനുസമുള്ള പ്രതലത്തിൽ തട്ടി പ്രകാശം തിരികെ വരുന്ന പ്രതിഭാസം.\n"
            "2. അപവർത്തനം (Refraction): പ്രകാശം ഒരു മാധ്യമത്തിൽ നിന്ന് മറ്റൊന്നിലേക്ക് കടക്കുമ്പോൾ ദിശ മാറുന്നു.\n"
            "3. പ്രിസത്തിലൂടെയുള്ള പ്രകാശപ്രകീർണ്ണനം (Dispersion): ധവളപ്രകാശം ഏഴ് നിറങ്ങളായി (VIBGYOR) പിരിയുന്നു."
        ),
        "source_dataset": "SCERT Kerala Samagra Syllabus",
    },
    {
        "title": "ഗണിതം — സമവാക്യങ്ങളും അനുപാതവും (Equations & Ratios)",
        "author": "SCERT Kerala",
        "language": "Malayalam", "language_code": "ml", "state_name": "Kerala",
        "board": "SCERT Kerala", "grade": "Class 8", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "malayalam, kerala, maths, equations, ratio, ഗണിതം",
        "description": "Kerala SCERT Class 8 Mathematics notes in Malayalam for government school learners.",
        "content_text": (
            "അധ്യായം: സമവാക്യങ്ങൾ (Equations)\n\n"
            "ഒരു സംഖ്യയോട് 5 കൂട്ടിയാൽ 17 കിട്ടുന്നു എങ്കിൽ, x + 5 = 17 => x = 12.\n"
            "അനുപാതം (Ratio): രണ്ട് അളവുകൾ തമ്മിലുള്ള താരതമ്യമാണ് അനുപാതം (a : b)."
        ),
        "source_dataset": "SCERT Kerala Samagra Syllabus",
    },

    # --- GUJARATI (GCERT / GSEB Gujarat) ---
    {
        "title": "વિજ્ઞાન — અમ્લ, બેઇઝ અને ક્ષાર (Acids, Bases and Salts)",
        "author": "GCERT / Gujarat State Textbook Board",
        "language": "Gujarati", "language_code": "gu", "state_name": "Gujarat",
        "board": "GCERT / GSEB Gujarat", "grade": "Class 7", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "gujarati, gcert, gujarat, science, acids, bases, litmus, વિજ્ઞાન",
        "description": "Gujarat State Board GCERT Class 7 Science chapter in Gujarati explaining acids, bases, natural indicators, and neutralization.",
        "content_text": (
            "પ્રકરણ ૫: એસિડ, બેઇઝ અને ક્ષાર\n\n"
            "૧. એસિડ (Acids): સ્વાદે ખાટા હોય છે અને ભૂરા લિટમસપત્રને લાલ બનાવે છે. ઉદા. લીંબુ (સાઇટ્રિક એસિડ), દહીં (લેક્ટિક એસિડ).\n"
            "૨. બેઇઝ (Bases): સ્વાદે તૂરા અને સ્પર્શે ચીકણા હોય છે. લાલ લિટમસપત્રને ભૂરું બનાવે છે.\n"
            "૩. તટસ્થીકરણ (Neutralization): એસિડ + બેઇઝ → ક્ષાર + પાણી + ઉષ્મા."
        ),
        "source_dataset": "GCERT Gujarat State Syllabus",
    },
    {
        "title": "ગણિત — ત્રિકોણ અને તેના ગુણધર્મો (Triangles & Properties)",
        "author": "GCERT Gandhinagar",
        "language": "Gujarati", "language_code": "gu", "state_name": "Gujarat",
        "board": "GCERT / GSEB Gujarat", "grade": "Class 7", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "gujarati, maths, triangle, geometry, gcert, ગણિત",
        "description": "GCERT Gujarat Class 7 Mathematics notes in Gujarati on angle sum property and types of triangles.",
        "content_text": (
            "પ્રકરણ: ત્રિકોણ અને તેના ગુણધર્મો\n\n"
            "• ત્રિકોણના ત્રણેય ખૂણાઓના માપનો સરવાળો હંમેશા ૧૮૦° હોય છે.\n"
            "• સમબાજુ ત્રિકોણની ત્રણેય બાજુઓ અને ત્રણેય ખૂણા (૬૦°) સમાન હોય છે."
        ),
        "source_dataset": "GCERT Gujarat State Syllabus",
    },

    # --- ODIA (OSEPA / SCERT Odisha) ---
    {
        "title": "ବିଜ୍ଞାନ — ପଦାର୍ଥ ଓ ରାସାୟନିକ ପରିବର୍ତ୍ତନ (Physical & Chemical Changes)",
        "author": "OSEPA / BSE Odisha",
        "language": "Odia", "language_code": "or", "state_name": "Odisha",
        "board": "OSEPA / SCERT Odisha", "grade": "Class 7", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "odia, osepa, odisha, science, chemical change, ବିଜ୍ଞାନ",
        "description": "Odisha State Government School Class 7 Science lesson in Odia covering physical changes, rusting of iron, and crystallization.",
        "content_text": (
            "ଅଧ୍ୟାୟ: ଭୌତିକ ଓ ରାସାୟନିକ ପରିବର୍ତ୍ତନ\n\n"
            "୧. ଭୌତିକ ପରିବର୍ତ୍ତନ (Physical Change): ଯେଉଁ ପରିବର୍ତ୍ତନରେ କୌଣସି ନୂତନ ପଦାର୍ଥ ସୃଷ୍ଟି ହୁଏ ନାହିଁ। ଉଦା: ବରଫ ତରଳି ପାଣି ହେବା।\n"
            "୨. ରାସାୟନିକ ପରିବର୍ତ୍ତନ (Chemical Change): ନୂତନ ପଦାର୍ଥ ସୃଷ୍ଟି ହୁଏ। ଉଦା: ଲୁହାରେ କଳଙ୍କି ଲାଗିବା (Rusting)।"
        ),
        "source_dataset": "OSEPA Odisha State Syllabus",
    },
    {
        "title": "ଗଣିତ — ଭଗ୍ନାଂଶ ଓ ଦଶମିକ ସଂଖ୍ୟା (Fractions & Decimals)",
        "author": "SCERT Odisha",
        "language": "Odia", "language_code": "or", "state_name": "Odisha",
        "board": "OSEPA / SCERT Odisha", "grade": "Class 7", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "odia, maths, fractions, decimals, odisha, ଗଣିତ",
        "description": "SCERT Odisha Class 7 Mathematics study material in Odia on fractions and decimals.",
        "content_text": (
            "ଅଧ୍ୟାୟ: ଭଗ୍ନାଂଶ ଓ ଦଶମିକ\n\n"
            "• ପ୍ରକୃତ ଭଗ୍ନାଂଶ: ଲବ < ହର (ଯଥା: 3/5)\n"
            "• ଅପ୍ରକୃତ ଭଗ୍ନାଂଶ: ଲବ ≥ ହର (ଯଥା: 7/4)\n"
            "• 0.5 × 0.2 = 0.10 = 0.1"
        ),
        "source_dataset": "OSEPA Odisha State Syllabus",
    },

    # --- PUNJABI (PSEB / SCERT Punjab) ---
    {
        "title": "ਵਿਗਿਆਨ — ਬਿਜਲੀ ਧਾਰਾ ਅਤੇ ਇਸਦੇ ਪ੍ਰਭਾਵ (Electric Current & Effects)",
        "author": "PSEB / SCERT Punjab",
        "language": "Punjabi", "language_code": "pa", "state_name": "Punjab",
        "board": "PSEB / SCERT Punjab", "grade": "Class 7", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "punjabi, pseb, punjab, science, electricity, circuit, ਵਿਗਿਆਨ",
        "description": "Punjab School Education Board (PSEB) Class 7 Science chapter in Punjabi covering electric circuits, heating effect, and electromagnets.",
        "content_text": (
            "ਅਧਿਆਇ: ਬਿਜਲੀ ਧਾਰਾ ਅਤੇ ਇਸਦੇ ਪ੍ਰਭਾਵ\n\n"
            "1. ਬਿਜਲੀ ਸਰਕਟ: ਸੈੱਲ, ਸਵਿੱਚ, ਬਲਬ ਅਤੇ ਤਾਰਾਂ ਦਾ ਬੰਦ ਰਸਤਾ।\n"
            "2. ਤਾਪ ਪ੍ਰਭਾਵ: ਜਦੋਂ ਤਾਰ ਵਿੱਚੋਂ ਬਿਜਲੀ ਲੰਘਦੀ ਹੈ ਤਾਂ ਉਹ ਗਰਮ ਹੋ ਜਾਂਦੀ ਹੈ (ਜਿਵੇਂ ਹੀਟਰ, ਫਿਊਜ਼)।\n"
            "3. ਚੁੰਬਕੀ ਪ੍ਰਭਾਵ: ਬਿਜਲੀ ਧਾਰਾ ਚੁੰਬਕੀ ਖੇਤਰ ਪੈਦਾ ਕਰਦੀ ਹੈ (ਇਲੈਕਟ੍ਰੋਮੈਗਨੇਟ)।"
        ),
        "source_dataset": "PSEB Punjab State Syllabus",
    },
    {
        "title": "ਗਣਿਤ — ਅਨੁਪਾਤ ਅਤੇ ਪ੍ਰਤੀਸ਼ਤ (Ratio & Percentage)",
        "author": "PSEB Mohali",
        "language": "Punjabi", "language_code": "pa", "state_name": "Punjab",
        "board": "PSEB / SCERT Punjab", "grade": "Class 8", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "punjabi, maths, percentage, ratio, pseb, ਗਣਿਤ",
        "description": "PSEB Class 8 Mathematics notes in Punjabi on percentages, profit/loss, and simple interest.",
        "content_text": (
            "ਅਧਿਆਇ: ਰਾਸ਼ੀਆਂ ਦੀ ਤੁਲਨਾ (Comparing Quantities)\n\n"
            "• ਪ੍ਰਤੀਸ਼ਤ (%) ਦਾ ਅਰਥ ਹੈ ਪ੍ਰਤੀ ਸੌ (per 100)।\n"
            "• ਸਧਾਰਨ ਵਿਆਜ (SI) = (ਮੂਲਧਨ × ਦਰ × ਸਮਾਂ) / 100"
        ),
        "source_dataset": "PSEB Punjab State Syllabus",
    },

    # --- URDU (JKBOSE / NCERT Urdu Medium) ---
    {
        "title": "سائنس — مادہ اور اس کی حالتیں (Matter and Its States)",
        "author": "JKBOSE / NCERT Urdu Wing",
        "language": "Urdu", "language_code": "ur", "state_name": "Jammu and Kashmir",
        "board": "JKBOSE / SCERT Jammu & Kashmir", "grade": "Class 9", "subject": "Science",
        "resource_type": "Textbook",
        "keywords": "urdu, jkbose, ncert, science, matter, solid, liquid, gas, سائنس",
        "description": "JKBOSE & NCERT Class 9 Science chapter in Urdu explaining properties of solids, liquids, gases, and evaporation.",
        "content_text": (
            "باب ۱: ہمارے آس پاس کا مادہ\n\n"
            "وہ تمام اشیاء جو جگہ گھیرتی ہیں اور وزن رکھتی ہیں مادہ (Matter) کہلاتی ہیں۔\n"
            "مادہ کی تین اہم حالتیں:\n"
            "۱۔ ٹھوس (Solid): مخصوص شکل اور حجم ہوتا ہے۔\n"
            "۲۔ مائع (Liquid): مخصوص حجم ہوتا ہے لیکن شکل برتن کے مطابق ہوتی ہے۔\n"
            "۳۔ گیس (Gas): نہ مخصوص شکل ہوتی ہے اور نہ حجم۔"
        ),
        "source_dataset": "JKBOSE / NCERT Urdu Syllabus",
    },
    {
        "title": "ریاضی — مثلث اور فیثاغورث کا مسئلہ (Triangles & Pythagoras)",
        "author": "NCERT / Telangana Urdu Medium Cell",
        "language": "Urdu", "language_code": "ur", "state_name": "Telangana",
        "board": "SCERT Telangana", "grade": "Class 10", "subject": "Mathematics",
        "resource_type": "Study Guide",
        "keywords": "urdu, maths, triangles, pythagoras, ریاضی",
        "description": "Urdu medium Class 10 Mathematics chapter on similar triangles and Pythagoras theorem.",
        "content_text": (
            "باب: مثلث (Triangles)\n\n"
            "قائمہ الزاویہ مثلث میں وتر کا مربع باقی دو اضلاع کے مربعوں کے مجموعے کے برابر ہوتا ہے: c² = a² + b²"
        ),
        "source_dataset": "SCERT / NCERT Urdu Syllabus",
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
            {"heading": "ಸಾರಾಂಶ ಮತ್ತು ಅಭ್ಯಾಸ", "bullets": ["ಸಂಕಲನದ ಅನನ್ಯಾಂಶ = 0", "ಗುಣಾಕಾರದ ಅನನ್ಯಾಂಶ = 1"], "formula": "a + 0 = a  |  a × 1 = a", "narration": "ಪರೀಕ್ಷೆಯಲ್ಲಿ ಅನನ್ಯಾಂಶ ಮತ್ತು ವಿಲೋಮಾಂಶದ ಪ್ರಶ್ನೆಗಳು ಬಹಳ ಮುಖ್ಯ."}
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
            {"heading": "प्रकाश संश्लेषण (Photosynthesis)", "bullets": ["पत्ते पौधों की खाद्य फैक्ट्री हैं", "क्लोरोफिल सूर्य के प्रकाश को अवशोषित करता है"], "formula": "6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂", "narration": "हरे पौधे सूर्य के प्रकाश में अपना भोजन स्वयं बनाते हैं।"}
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
            {"heading": "Pressure = Force / Area", "bullets": ["Smaller contact area produces greater pressure", "Why school bag straps are wide and knife edges are sharp"], "formula": "P = F / A (Unit: Pascal)", "narration": "Pressure increases when the same force acts on a smaller surface area."}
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
            {"heading": "ஒளி எதிரொளிப்பு (Reflection of Light)", "bullets": ["படுகோணம் = எதிரொளிப்புக் கோணம்", "சமதள ஆடியில் தோன்றும் பிம்பம் மாய பிம்பம்"], "formula": "∠i = ∠r", "narration": "ஒளி ஒரு பளபளப்பான தளத்தில் பட்டுத் திரும்புவதே எதிரொளிப்பு ஆகும்."}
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
            {"heading": "కిరణజన్య సంయోగక్రియ సమీకరణం", "bullets": ["క్లోరోప్లాస్ట్‌లో కాంతి చర్య మరియు నిష్కాంతి చర్య జరుగుతాయి", "అయోడిన్ పరీక్ష ద్వారా పిండి పదార్థం నిర్ధారించబడుతుంది"], "formula": "6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂ + 6H₂O", "narration": "మొక్కలు సూర్యరశ్మి సహాయంతో ఆహారాన్ని తయారు చేసుకుంటాయి."}
        ],
    },
    {
        "title": "सजीवांचे वर्गीकरण — Five Kingdom Classification",
        "instructor": "प्रा. सुजाता देशमुख (Balbharati)",
        "language": "Marathi", "language_code": "mr", "state_name": "Maharashtra",
        "board": "SCERT Maharashtra (Balbharati)", "grade": "Class 8", "subject": "Science",
        "duration_minutes": 11,
        "keywords": "marathi, classification, science, balbharati, video",
        "description": "Marathi interactive lesson on Whittaker's 5-kingdom classification of living organisms.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "व्हिटाकरची पंचसृष्टी वर्गीकरण पद्धती", "bullets": ["मोनेरा, प्रोटिस्टा, कवक, वनस्पती, प्राणी", "पेशीरचना व पोषणपद्धतीवर आधारित"], "formula": "Monera → Protista → Fungi → Plantae → Animalia", "narration": "सजीवांच्या अभ्यासासाठी वर्गीकरण अत्यंत उपयुक्त ठरते."}
        ],
    },
    {
        "title": "তাপ ও আলো — Heat Transfer & Reflection (WBBSE)",
        "instructor": "অনির্বাণ সেন (Banglar Shiksha)",
        "language": "Bengali", "language_code": "bn", "state_name": "West Bengal",
        "board": "WBBSE / SCERT West Bengal", "grade": "Class 8", "subject": "Science",
        "duration_minutes": 14,
        "keywords": "bengali, heat, light, wbbse, video",
        "description": "Bengali medium Banglar Shiksha physics lesson on conduction, convection, radiation, and mirrors.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "তাপ সঞ্চালনের পদ্ধতি", "bullets": ["পরিবহন: কঠিন পদার্থে", "পরিচলন: তরল ও গ্যাসে", "বিকিরণ: মাধ্যম ছাড়াই"], "formula": "Q = m × s × Δt", "narration": "তাপ সর্বদা উষ্ণতর বস্তু থেকে শীতলতর বস্তুর দিকে প্রবাহিত হয়।"}
        ],
    },
    {
        "title": "പ്രകാശവിസ്മയങ്ങൾ — Dispersion & Lenses (KITE Victers)",
        "instructor": "ഡോ. അഞ്ജലി മേനോൻ (SCERT Kerala)",
        "language": "Malayalam", "language_code": "ml", "state_name": "Kerala",
        "board": "SCERT Kerala", "grade": "Class 7", "subject": "Science",
        "duration_minutes": 13,
        "keywords": "malayalam, light, dispersion, kerala, video",
        "description": "Malayalam KITE Victers style lesson on rainbow formation, prisms, and convex/concave lenses.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "പ്രകാശപ്രകീർണ്ണനം (Dispersion)", "bullets": ["ധവളപ്രകാശം 7 നിറങ്ങളായി വേർതിരിയുന്നു", "മഴവില്ല് പ്രകൃതിദത്ത പ്രകീർണ്ണനത്തിന് ഉദാഹരണമാണ്"], "formula": "V - I - B - G - Y - O - R", "narration": "പ്രിസത്തിലൂടെ കടന്നുപോകുമ്പോൾ പ്രകാശം ഏഴ് നിറങ്ങളായി വിഭജിക്കപ്പെടുന്നു."}
        ],
    },
    {
        "title": "એસિડ, બેઇઝ અને ક્ષાર — Acid-Base Indicators Lab",
        "instructor": "પરેશ પટેલ (GCERT Vande Gujarat)",
        "language": "Gujarati", "language_code": "gu", "state_name": "Gujarat",
        "board": "GCERT / GSEB Gujarat", "grade": "Class 7", "subject": "Science",
        "duration_minutes": 12,
        "keywords": "gujarati, acid, base, litmus, gcert, video",
        "description": "Gujarati medium Science lesson demonstrating litmus, turmeric, and phenolphthalein indicator tests.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "લિટમસ કસોટી", "bullets": ["એસિડ: ભૂરા લિટમસને લાલ કરે છે", "બેઇઝ: લાલ લિટમસને ભૂરું કરે છે"], "formula": "Acid + Base → Salt + Water", "narration": "એસિડ અને બેઇઝ વચ્ચેની પ્રક્રિયાને તટસ્થીકરણ કહે છે."}
        ],
    },
    {
        "title": "ଭୌତିକ ଓ ରାସାୟନିକ ପରିବର୍ତ୍ତନ (Odisha Madhu App Lesson)",
        "instructor": "ସୁଚିତ୍ରା ମିଶ୍ର (OSEPA Odisha)",
        "language": "Odia", "language_code": "or", "state_name": "Odisha",
        "board": "OSEPA / SCERT Odisha", "grade": "Class 7", "subject": "Science",
        "duration_minutes": 11,
        "keywords": "odia, chemical change, osepa, science, video",
        "description": "Odia government school science video explaining reversible physical changes vs chemical reactions.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "ରାସାୟନିକ ପରିବର୍ତ୍ତନ", "bullets": ["ନୂତନ ପଦାର୍ଥ ସୃଷ୍ଟି ହୁଏ", "ଲୁହାରେ କଳଙ୍କି ଲାଗିବା ଏକ ରାସାୟନିକ ପରିବର୍ତ୍ତନ"], "formula": "Fe + O₂ + H₂O → Fe₂O₃·xH₂O", "narration": "କଳଙ୍କି ରୋକିବା ପାଇଁ ଗାଲଭାନାଇଜେସନ୍ ଏବଂ ରଙ୍ଗ ବ୍ୟବହାର କରାଯାଏ।"}
        ],
    },
    {
        "title": "ਬਿਜਲੀ ਧਾਰਾ ਅਤੇ ਸਰਕਟ — Electric Circuits (PSEB)",
        "instructor": "ਹਰਪ੍ਰੀਤ ਸਿੰਘ (SCERT Punjab)",
        "language": "Punjabi", "language_code": "pa", "state_name": "Punjab",
        "board": "PSEB / SCERT Punjab", "grade": "Class 7", "subject": "Science",
        "duration_minutes": 12,
        "keywords": "punjabi, electricity, circuit, pseb, video",
        "description": "Punjabi medium science lesson covering circuit symbols, electric fuse, and electromagnets.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "ਬਿਜਲੀ ਦੇ ਪ੍ਰਭਾਵ", "bullets": ["ਤਾਪ ਪ੍ਰਭਾਵ: ਬਿਜਲੀ ਪ੍ਰੈੱਸ ਅਤੇ ਹੀਟਰ", "ਚੁੰਬਕੀ ਪ੍ਰਭਾਵ: ਬਿਜਲੀ ਘੰਟੀ (Electric Bell)"], "formula": "V = I × R (Ohm's Law)", "narration": "ਬਿਜਲੀ ਫਿਊਜ਼ ਓਵਰਲੋਡਿੰਗ ਤੋਂ ਘਰ ਦੇ ਉਪਕਰਨਾਂ ਦੀ ਰੱਖਿਆ ਕਰਦਾ ਹੈ।"}
        ],
    },
    {
        "title": "مادہ اور اس کی حالتیں — States of Matter (JKBOSE)",
        "instructor": "پروفیسر فرحان احمد (NCERT Urdu)",
        "language": "Urdu", "language_code": "ur", "state_name": "Jammu and Kashmir",
        "board": "JKBOSE / SCERT Jammu & Kashmir", "grade": "Class 9", "subject": "Science",
        "duration_minutes": 14,
        "keywords": "urdu, matter, solid, liquid, gas, jkbose, video",
        "description": "Urdu medium Class 9 Science lesson explaining molecular arrangement in solids, liquids, and gases.",
        "video_url": "",
        "lesson_slides": [
            {"heading": "مادہ کی حالتیں", "bullets": ["ٹھوس میں ذرات بہت قریب ہوتے ہیں", "درجہ حرارت بڑھانے سے حالت بدلتی ہے"], "formula": "Solid ⇄ Liquid ⇄ Gas", "narration": "برف کا پگھلنا اور پانی کا بھاپ بننا مادہ کی حالتوں کی تبدیلی کی مثالیں ہیں۔"}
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
        "description": "Hindi NCERT quiz covering Crop Production, Microorganisms, and Indian Constitution.",
        "source_dataset": "Kaggle: shikshaedge-ncert-curriculum-dataset & NCERT",
        "questions": [
            ("खरीफ की फसल किस मौसम में बोई जाती है?", "शीत ऋतु", "वर्षा ऋतु", "ग्रीष्म ऋतु", "बसंत ऋतु", "B", "खरीफ फसलें जैसे धान और मक्का जून से सितंबर के बीच वर्षा ऋतु में बोई जाती हैं।"),
            ("भारतीय संविधान के जनक के रूप में किसे जाना जाता है?", "महात्मा गांधी", "डॉ. भीमराव अंबेडकर", "सरदार पटेल", "जवाहरलाल नेहरू", "B", "डॉ. भीमराव अंबेडकर प्रारूप समिति के अध्यक्ष थे।"),
            ("रबी फसल का सही उदाहरण कौन-सा है?", "धान और मक्का", "गेहूं और चना", "सोयाबीन", "कपास", "B", "गेहूं, चना और सरसों शीत ऋतु में बोई जाने वाली रबी फसलें हैं।"),
        ],
    },
    {
        "title": "NCERT Class 8 & 5 — Science, EVS & ICT Quiz (English)",
        "language": "English", "language_code": "en", "state_name": "Delhi",
        "board": "NCERT (Central / KVS / JNV)", "grade": "Class 8", "subject": "Science",
        "description": "English NCERT quiz combining Physics (Force & Pressure), Class 5 EVS (Super Senses & Glucose), and Computer Fundamentals.",
        "source_dataset": "Kaggle: ncert-qa-dataset & evs-class-v",
        "questions": [
            ("What is the SI unit of Pressure?", "Newton", "Joule", "Pascal", "Watt", "C", "Pressure = Force / Area, measured in N/m² or Pascal (Pa)."),
            ("Why does chewing chapati or rice slowly make it taste sweet?", "Saliva converts starch into sugar", "Stomach acid enters the mouth", "Water evaporates", "Proteins break down", "A", "Salivary amylase enzyme breaks complex starch into simpler sweet sugars."),
            ("Which component is called the brain of the computer?", "RAM", "Hard Disk", "CPU", "Monitor", "C", "The Central Processing Unit (CPU) executes all arithmetic, logical, and control instructions."),
            ("Why do school bags have wide straps?", "To increase pressure", "To reduce pressure by increasing area", "To decrease mass", "To increase friction", "B", "Wider straps distribute the weight over a larger shoulder area, reducing pressure."),
        ],
    },
    {
        "title": "Samacheer Kalvi Class 8 — அறிவியல் வினாடி வினா (Tamil)",
        "language": "Tamil", "language_code": "ta", "state_name": "Tamil Nadu",
        "board": "SCERT Tamil Nadu (Samacheer Kalvi)", "grade": "Class 8", "subject": "Science",
        "description": "Tamil Nadu SCERT Samacheer Kalvi Science quiz on Light, Mirrors, and Mensuration.",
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
    {
        "title": "Balbharati Class 8 — सामान्य विज्ञान चाचणी (Marathi)",
        "language": "Marathi", "language_code": "mr", "state_name": "Maharashtra",
        "board": "SCERT Maharashtra (Balbharati)", "grade": "Class 8", "subject": "Science",
        "description": "Maharashtra State Board Balbharati Class 8 Science & History quiz in Marathi.",
        "source_dataset": "Maharashtra Balbharati Question Bank",
        "questions": [
            ("रॉबर्ट व्हिटाकर यांनी सजीवांचे वर्गीकरण किती सृष्टींमध्ये केले?", "तीन", "चार", "पाच", "सहा", "C", "मोनेरा, प्रोटिस्टा, कवक, वनस्पती आणि प्राणी अशा पाच सृष्टी आहेत."),
            ("भारत कोणत्या वर्षी स्वतंत्र झाला?", "१९४२", "१९४७", "१९५०", "१८५७", "B", "१५ ऑगस्ट १९४७ रोजी भारत स्वतंत्र झाला."),
        ],
    },
    {
        "title": "WBBSE Class 8 — বিজ্ঞান ও গণিত কুইজ (Bengali)",
        "language": "Bengali", "language_code": "bn", "state_name": "West Bengal",
        "board": "WBBSE / SCERT West Bengal", "grade": "Class 8", "subject": "Science",
        "description": "West Bengal Board WBBSE Class 8 Science & Algebra quiz in Bengali.",
        "source_dataset": "WBBSE Question Bank",
        "questions": [
            ("তাপের SI একক কী?", "কেলভিন", "জুল", "ওয়াট", "নিউটন", "B", "তাপ এক প্রকার শক্তি, তাই এর SI একক জুল (Joule)।"),
            ("সূর্য থেকে পৃথিবীতে তাপ কোন পদ্ধতিতে আসে?", "পরিবহন", "পরিচলন", "বিকিরণ", "প্রতিসরণ", "C", "বিকিরণ পদ্ধতিতে মাধ্যম ছাড়াই তাপ সঞ্চালিত হয়।"),
        ],
    },
    {
        "title": "SCERT Kerala Class 7 — അടിസ്ഥാന ശാസ്ത്ര ക്വിസ് (Malayalam)",
        "language": "Malayalam", "language_code": "ml", "state_name": "Kerala",
        "board": "SCERT Kerala", "grade": "Class 7", "subject": "Science",
        "description": "Kerala SCERT Class 7 Basic Science quiz in Malayalam.",
        "source_dataset": "SCERT Kerala Question Bank",
        "questions": [
            ("ധവളപ്രകാശം പ്രിസത്തിലൂടെ കടന്നുപോകുമ്പോൾ എത്ര നിറങ്ങളായി പിരിയുന്നു?", "5", "6", "7", "8", "C", "VIBGYOR എന്ന 7 നിറങ്ങളായി പ്രകാശം പിരിയുന്നു."),
            ("ത്രികോണത്തിന്റെ മൂന്ന് കോണുകളുടെ തുക എത്രയാണ്?", "90°", "180°", "270°", "360°", "B", "ഏതൊരു ത്രികോണത്തിന്റെയും ആന്തരകോണുകളുടെ തുക 180° ആണ്."),
        ],
    },
    {
        "title": "GCERT Gujarat Class 7 — વિજ્ઞાન ક્વિઝ (Gujarati)",
        "language": "Gujarati", "language_code": "gu", "state_name": "Gujarat",
        "board": "GCERT / GSEB Gujarat", "grade": "Class 7", "subject": "Science",
        "description": "Gujarat GCERT Class 7 Science quiz on Acids, Bases, and Neutralization.",
        "source_dataset": "GCERT Gujarat Question Bank",
        "questions": [
            ("એસિડ ભૂરા લિટમસપત્રને કયા રંગનું બનાવે છે?", "લીલું", "લાલ", "પીળું", "સફેદ", "B", "એસિડ ભૂરા લિટમસપત્રને લાલ બનાવે છે."),
            ("એસિડ અને બેઇઝ વચ્ચેની પ્રક્રિયાથી શું બને છે?", "ક્ષાર અને પાણી", "માત્ર વાયુ", "માત્ર ધાતુ", "એસિડ", "A", "તટસ્થીકરણ પ્રક્રિયામાં ક્ષાર અને પાણી બને છે."),
        ],
    },
    {
        "title": "OSEPA Odisha Class 7 — ବିଜ୍ଞାନ କୁଇଜ୍ (Odia)",
        "language": "Odia", "language_code": "or", "state_name": "Odisha",
        "board": "OSEPA / SCERT Odisha", "grade": "Class 7", "subject": "Science",
        "description": "Odisha State Government School Class 7 Science quiz in Odia.",
        "source_dataset": "OSEPA Odisha Question Bank",
        "questions": [
            ("ଲୁହାରେ କଳଙ୍କି ଲାଗିବା କେଉଁ ପ୍ରକାରର ପରିବର୍ତ୍ତନ?", "ଭୌତିକ ପରିବର୍ତ୍ତନ", "ରାସାୟନିକ ପରିବର୍ତ୍ତନ", "ଆକାର ପରିବର୍ତ୍ତନ", "ତାପ ପରିବର୍ତ୍ତନ", "B", "କଳଙ୍କି ଏକ ନୂତନ ପଦାର୍ଥ (ଆଇରନ୍ ଅକ୍ସାଇଡ୍), ତେଣୁ ଏହା ରାସାୟନିକ ପରିବର୍ତ୍ତନ।"),
        ],
    },
    {
        "title": "PSEB Punjab Class 7 — ਵਿਗਿਆਨ ਕੁਇਜ਼ (Punjabi)",
        "language": "Punjabi", "language_code": "pa", "state_name": "Punjab",
        "board": "PSEB / SCERT Punjab", "grade": "Class 7", "subject": "Science",
        "description": "Punjab PSEB Class 7 Science quiz in Punjabi on Electric Current & Circuits.",
        "source_dataset": "PSEB Punjab Question Bank",
        "questions": [
            ("ਓਵਰਲੋਡਿੰਗ ਤੋਂ ਘਰੇਲੂ ਉਪਕਰਨਾਂ ਦੀ ਰੱਖਿਆ ਲਈ ਕੀ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ?", "ਬਿਜਲੀ ਫਿਊਜ਼", "ਸੈੱਲ", "ਚੁੰਬਕ", "ਬਲਬ", "A", "ਬਿਜਲੀ ਫਿਊਜ਼ ਵੱਧ ਕਰੰਟ ਆਉਣ ਤੇ ਪਿਘਲ ਕੇ ਸਰਕਟ ਤੋੜ ਦਿੰਦਾ ਹੈ।"),
        ],
    },
    {
        "title": "JKBOSE / NCERT Class 9 — سائنس کوئز (Urdu)",
        "language": "Urdu", "language_code": "ur", "state_name": "Jammu and Kashmir",
        "board": "JKBOSE / SCERT Jammu & Kashmir", "grade": "Class 9", "subject": "Science",
        "description": "Urdu medium Class 9 Science quiz on States of Matter.",
        "source_dataset": "JKBOSE / NCERT Urdu Question Bank",
        "questions": [
            ("مادہ کی کس حالت کی شکل اور حجم دونوں مخصوص ہوتے ہیں؟", "گیس", "مائع", "ٹھوس", "پلازما", "C", "ٹھوس (Solid) میں ذرات مضبوطی سے جڑے ہوتے ہیں اس لیے اس کی شکل اور حجم مقرر ہوتے ہیں۔"),
        ],
    },
]

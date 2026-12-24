import json
import os

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "career_data.json")


def _res(name, rtype, link=""):
    return {"name": name, "type": rtype, "link": link}


CAT_RES = {
    "it": {
        "basics": [
            _res("CS50 - Introduction to Computer Science", "Free course", "https://cs50.harvard.edu"),
            _res("freeCodeCamp", "Free platform", "https://www.freecodecamp.org"),
            _res("Python for Everybody (Coursera)", "Course", "https://www.coursera.org/specializations/python"),
        ],
        "intermediate": [
            _res("The Odin Project", "Free full-stack", "https://www.theodinproject.com"),
            _res("LeetCode", "Practice", "https://leetcode.com"),
            _res("GitHub Learning Lab", "Practice", "https://skills.github.com"),
        ],
        "advanced": [
            _res("System Design Primer", "Free resource", "https://github.com/donnemartin/system-design-primer"),
            _res("Google Machine Learning Crash Course", "Free course", "https://developers.google.com/machine-learning/crash-course"),
            _res("AWS / Azure certification paths", "Certification", "https://aws.amazon.com/certification"),
        ],
    },
    "engineering": {
        "basics": [
            _res("Khan Academy - Physics & Math", "Free course", "https://www.khanacademy.org"),
            _res("MIT OpenCourseWare - Intro to Engineering", "Free course", "https://ocw.mit.edu"),
        ],
        "intermediate": [
            _res("Coursera - Engineering courses", "Course", "https://www.coursera.org"),
            _res("NPTEL Engineering Lectures", "Free lectures", "https://nptel.ac.in"),
        ],
        "advanced": [
            _res("EdX - Advanced Engineering Specializations", "Course", "https://www.edx.org"),
            _res("IEEE Resources", "Research", "https://www.ieee.org"),
            _res("Coursera - Robotics Specialization", "Course", "https://www.coursera.org"),
        ],
    },
    "medical": {
        "basics": [
            _res("Khan Academy - Biology & Chemistry", "Free course", "https://www.khanacademy.org"),
            _res("Crash Course Biology", "Free videos", "https://thecrashcourse.com"),
        ],
        "intermediate": [
            _res("Anki (spaced repetition)", "Study tool", "https://apps.ankiweb.net"),
            _res("First Aid USMLE / NEET prep books", "Books"),
        ],
        "advanced": [
            _res("Coursera - Medical & Public Health", "Course", "https://www.coursera.org"),
            _res("PubMed for research", "Database", "https://pubmed.ncbi.nlm.nih.gov"),
            _res("Complete Anatomy", "Tool", "https://3d4medical.com"),
        ],
    },
    "business": {
        "basics": [
            _res("Khan Academy - Economics & Finance", "Free course", "https://www.khanacademy.org"),
            _res("Coursera - Business Foundations", "Course", "https://www.coursera.org"),
        ],
        "intermediate": [
            _res("Harvard Business School Online", "Course", "https://online.hbs.edu"),
            _res("Wall Street Prep - Financial Modeling", "Course", "https://www.wallstreetprep.com"),
        ],
        "advanced": [
            _res("Coursera - MBA Essentials", "Course", "https://www.coursera.org"),
            _res("LinkedIn Learning - Management", "Course", "https://www.linkedin.com/learning"),
            _res("Harvard Business Review", "Reading", "https://hbr.org"),
        ],
    },
    "finance": {
        "basics": [
            _res("Khan Academy - Finance & Capital Markets", "Free course", "https://www.khanacademy.org"),
            _res("CA Foundation (ICAI)", "Exam track", "https://www.icai.org"),
        ],
        "intermediate": [
            _res("Coursera - Financial Markets (Yale)", "Course", "https://www.coursera.org/learn/financial-markets-global"),
            _res("Wall Street Prep - Financial Modeling", "Course", "https://www.wallstreetprep.com"),
        ],
        "advanced": [
            _res("CFA Program (CFA Institute)", "Certification", "https://www.cfainstitute.org"),
            _res("NSE - Investment analysis courses", "Course", "https://www.nseindia.com"),
        ],
    },
    "creative": {
        "basics": [
            _res("Canva Design School", "Free course", "https://www.canva.com/designschool"),
            _res("Proko - Drawing fundamentals", "Course", "https://www.proko.com"),
            _res("Skillshare - Creative basics", "Course", "https://www.skillshare.com"),
        ],
        "intermediate": [
            _res("Adobe Creative Cloud tutorials", "Tutorials", "https://helpx.adobe.com"),
            _res("Behance & Dribbble for portfolio", "Portfolio", "https://www.behance.net"),
        ],
        "advanced": [
            _res("Google UX Design Certificate", "Certification", "https://www.coursera.org/professional-certificates/google-ux-design"),
            _res("Figma tutorials", "Tool", "https://www.figma.com"),
            _res("Coursera - UI/UX Specialization", "Course", "https://www.coursera.org"),
        ],
    },
    "law": {
        "basics": [
            _res("Khan Academy - Civics & Government", "Free course", "https://www.khanacademy.org"),
            _res("Legal fundamentals (Indian Constitution)", "Book"),
        ],
        "intermediate": [
            _res("Lawctopus articles", "Articles", "https://www.lawctopus.com"),
            _res("Moot court practice", "Practice"),
        ],
        "advanced": [
            _res("Coursera - Constitutional Law", "Course", "https://www.coursera.org"),
            _res("SCC Online / Manupatra", "Research", "https://www.scconline.com"),
            _res("Casebriefs reading practice", "Reading", "https://www.casebriefs.com"),
        ],
    },
    "science": {
        "basics": [
            _res("Khan Academy - Physics, Chem, Math", "Free course", "https://www.khanacademy.org"),
            _res("Crash Course Science", "Free videos", "https://thecrashcourse.com"),
        ],
        "intermediate": [
            _res("MIT OpenCourseWare", "Free course", "https://ocw.mit.edu"),
            _res("NPTEL Science courses", "Free lectures", "https://nptel.ac.in"),
        ],
        "advanced": [
            _res("Research papers via Google Scholar", "Research", "https://scholar.google.com"),
            _res("Coursera - Advanced Science Specializations", "Course", "https://www.coursera.org"),
            _res("Nature Education Scitable", "Reading", "https://www.nature.com/scitable"),
        ],
    },
    "arts": {
        "basics": [
            _res("Khan Academy - Art History", "Free course", "https://www.khanacademy.org"),
            _res("Coursera - Humanities courses", "Course", "https://www.coursera.org"),
        ],
        "intermediate": [
            _res("edX - Social Sciences", "Course", "https://www.edx.org"),
            _res("YourStory / Medium - writing practice", "Practice", "https://medium.com"),
        ],
        "advanced": [
            _res("Coursera - Advanced Humanities", "Course", "https://www.coursera.org"),
            _res("Open access journals", "Research", "https://www.doaj.org"),
        ],
    },
    "gov": {
        "basics": [
            _res("NCERT Polity & History (foundation)", "Books", "https://ncert.nic.in"),
            _res("NDA foundation prep", "Exam track", "https://upsc.gov.in"),
        ],
        "intermediate": [
            _res("SSC CGL preparation resources", "Exam track", "https://ssc.gov.in"),
            _res("Mrunal / free UPSC current affairs", "Free content", "https://mrunal.org"),
            _res("Sleepy Classes free lectures", "Free lectures", "https://www.sleepyclasses.com"),
        ],
        "advanced": [
            _res("UPSC CSE - official syllabus & papers", "Exam track", "https://upsc.gov.in"),
            _res("Vision IAS / Rau's free resources", "Material", "https://www.visionias.in"),
            _res("IGNOU materials for Public Admin", "Course", "https://ignou.ac.in"),
        ],
    },
    "aviation": {
        "basics": [
            _res("DGCA ground school syllabus (air regs, navigation, meteorology)", "Books", "https://dgca.gov.in"),
            _res("GroundSchool ATPL question banks", "Practice", "https://www.groundschool.co.uk"),
            _res("Khan Academy - Physics for aerodynamics", "Free course", "https://www.khanacademy.org"),
        ],
        "intermediate": [
            _res("Flying training at DGCA-approved FTOs", "Training", "https://dgca.gov.in"),
            _res("Radio Telephony Restricted (RTR) licence", "Certification", "https://dot.gov.in"),
        ],
        "advanced": [
            _res("ATPL (frozen) theory - DGCA", "Certification", "https://dgca.gov.in"),
            _res("CPL hours build-up + type rating", "Training", "https://www.caegondia.com"),
            _res("Airline cadet pilot programmes", "Program", "https://www.airindia.in"),
        ],
    },
    "education": {
        "basics": [
            _res("NCERT study material (foundation)", "Books", "https://ncert.nic.in"),
            _res("DIKSHA portal - teaching resources", "Free platform", "https://diksha.gov.in"),
        ],
        "intermediate": [
            _res("B.Ed entrance preparation resources", "Exam track", "https://www.nta.ac.in"),
            _res("CTET / TET preparation books", "Books"),
        ],
        "advanced": [
            _res("NISHTHA teacher training modules", "Course", "https://diksha.gov.in"),
            _res("Coursera - Teaching specializations", "Course", "https://www.coursera.org"),
            _res("IGNOU B.Ed / M.Ed materials", "Course", "https://ignou.ac.in"),
        ],
    },
}

EXTRA_RES = {
    "software": {
        "intermediate": [
            _res("Harvard CS50 Web Programming", "Course", "https://cs50.harvard.edu/web"),
        ],
        "advanced": [
            _res("AWS Certified Developer Course", "Certification", "https://aws.amazon.com/certification"),
        ],
    },
    "ai": {
        "intermediate": [
            _res("Andrew Ng - Machine Learning (Coursera)", "Course", "https://www.coursera.org/learn/machine-learning"),
            _res("Kaggle Learn - Python & ML", "Practice", "https://www.kaggle.com/learn"),
            _res("fast.ai Practical Deep Learning", "Course", "https://www.fast.ai"),
        ],
        "advanced": [
            _res("DeepLearning.AI Specialization", "Course", "https://www.coursera.org/specializations/deep-learning"),
            _res("NPTEL AI/ML courses", "Free lectures", "https://nptel.ac.in"),
        ],
    },
    "cybersecurity": {
        "basics": [
            _res("TryHackMe - beginner rooms", "Free practice", "https://tryhackme.com"),
            _res("CS50 Cybersecurity", "Free course", "https://cs50.harvard.edu/cybersecurity"),
        ],
        "intermediate": [
            _res("Hack The Box", "Practice", "https://www.hackthebox.com"),
            _res("CompTIA Security+ training", "Certification", "https://www.comptia.org"),
            _res("SANS free resources", "Reading", "https://www.sans.org"),
        ],
        "advanced": [
            _res("OSCP preparation (OffSec)", "Certification", "https://www.offsec.com"),
            _res("CISSP (ISC2)", "Certification", "https://www.isc2.org"),
            _res("NPTEL Cybersecurity courses", "Free lectures", "https://nptel.ac.in"),
        ],
    },
    "cloud": {
        "basics": [
            _res("AWS Training - cloud foundations", "Free course", "https://aws.amazon.com/training"),
            _res("Azure fundamentals (Microsoft Learn)", "Free course", "https://learn.microsoft.com/training"),
        ],
        "intermediate": [
            _res("Google Cloud Skills Boost", "Practice", "https://www.cloudskillsboost.google"),
            _res("AWS Certified Cloud Practitioner", "Certification", "https://aws.amazon.com/certification"),
            _res("Kubernetes (K8s) basics", "Practice", "https://kubernetes.io"),
        ],
        "advanced": [
            _res("AWS Solutions Architect Associate", "Certification", "https://aws.amazon.com/certification"),
            _res("DevOps Engineer path (Azure)", "Certification", "https://learn.microsoft.com/training"),
            _res("NPTEL Cloud Computing", "Free lectures", "https://nptel.ac.in"),
        ],
    },
    "finance": {
        "intermediate": [
            _res("Bloomberg Market Concepts", "Practice", "https://www.bloomberg.com/professional"),
        ],
        "advanced": [
            _res("Coursera - MBA Essentials", "Course", "https://www.coursera.org"),
        ],
    },
    "animation": {
        "basics": [
            _res("Blender - free 3D tutorials", "Free tool", "https://www.blender.org"),
        ],
        "intermediate": [
            _res("After Effects tutorials (Adobe)", "Tutorials", "https://helpx.adobe.com"),
            _res("Unreal Engine learning", "Free tool", "https://www.unrealengine.com"),
            _res("Behance / ArtStation for portfolio", "Portfolio", "https://www.artstation.com"),
        ],
        "advanced": [
            _res("Animation Mentor / online animation schools", "Course", "https://www.animationmentor.com"),
            _res("VFX & filmmaking (FTII / NID workshops)", "Institutes", "https://www.ftii.ac.in"),
            _res("Unity / Unreal game pipelines", "Practice", "https://unity.com"),
        ],
    },
}

FIELD_META = {
    "software": {
        "label": "Software / IT",
        "category": "it",
        "skills": ["logical thinking", "programming basics", "problem solving", "math"],
        "careers": ["Software Developer", "Data Scientist", "AI/ML Engineer", "Full-Stack Developer", "Cybersecurity Analyst"],
        "degrees": "B.Tech/B.E. (Computer Science) or BCA / B.Sc. CS",
        "exams": ["JEE Main / JEE Advanced (for IITs)", "University entrance tests", "CUET for DU/central unis"],
    },
    "engineering": {
        "label": "Engineering",
        "category": "engineering",
        "skills": ["math", "physics", "problem solving", "mechanical reasoning"],
        "careers": ["Mechanical Engineer", "Civil Engineer", "Electrical Engineer", "Robotics Engineer", "Aerospace Engineer"],
        "degrees": "B.Tech/B.E. in the chosen branch",
        "exams": ["JEE Main / JEE Advanced", "BITSAT", "State engineering entrances"],
    },
    "medical": {
        "label": "Medical / Health Sciences",
        "category": "medical",
        "skills": ["biology", "memory", "empathy", "attention to detail"],
        "careers": ["Doctor (MBBS/MD)", "Surgeon", "Nurse", "Physiotherapist", "Pharmacist", "Medical Researcher"],
        "degrees": "MBBS / BDS / BAMS / B.Sc. Nursing",
        "exams": ["NEET-UG (MBBS/BDS)", "University-specific tests"],
    },
    "business": {
        "label": "Business & Management",
        "category": "business",
        "skills": ["communication", "leadership", "math", "analytical thinking"],
        "careers": ["Financial Analyst", "Marketing Manager", "Entrepreneur", "CA / CPA", "Management Consultant"],
        "degrees": "BBA / B.Com / BMS",
        "exams": ["CUET (for DU colleges)", "IPMAT / JIPMAT (for IIM UG)", "SET (Symbiosis)"],
    },
    "design": {
        "label": "Design & UX",
        "category": "creative",
        "skills": ["creativity", "drawing", "observation", "visual thinking"],
        "careers": ["UI/UX Designer", "Graphic Designer", "Animator", "Fashion Designer", "Art Director"],
        "degrees": "B.Des / BFA / B.Sc. Design",
        "exams": ["NID DAT", "NIFT entrance", "UCEED (for IIT design)"],
    },
    "law": {
        "label": "Law",
        "category": "law",
        "skills": ["reading", "argumentation", "memory", "analytical thinking"],
        "careers": ["Corporate Lawyer", "Civil Judge", "Public Prosecutor", "Legal Advisor", "Legal Researcher"],
        "degrees": "BA LLB (5-year integrated)",
        "exams": ["CLAT", "AILET", "LSAT-India", "CUET (law)"],
    },
    "science": {
        "label": "Science & Research",
        "category": "science",
        "skills": ["curiosity", "math", "analysis", "experimentation"],
        "careers": ["Research Scientist", "Physicist", "Chemist", "Biotechnologist", "Data Scientist"],
        "degrees": "B.Sc. (Hons) in chosen subject",
        "exams": ["CUET", "IISER Aptitude Test (IAT)", "NEST"],
    },
    "arts": {
        "label": "Arts & Humanities",
        "category": "arts",
        "skills": ["writing", "empathy", "communication", "critical thinking"],
        "careers": ["Psychologist", "Journalist", "Teacher/Professor", "Sociologist", "Content Writer"],
        "degrees": "BA (Hons) in chosen subject",
        "exams": ["CUET", "University-specific tests"],
    },
    "ai": {
        "label": "Artificial Intelligence & Data Science",
        "category": "it",
        "skills": ["programming basics", "math", "analytical thinking", "curiosity", "logical thinking"],
        "careers": ["AI Engineer", "Machine Learning Engineer", "Data Scientist", "MLOps Engineer", "AI Research Scientist"],
        "degrees": "B.Tech (AI & DS) / B.Sc. Data Science / BCA",
        "exams": ["JEE Main", "CUET", "University-specific AI/DS programs"],
    },
    "cybersecurity": {
        "label": "Cybersecurity",
        "category": "it",
        "skills": ["logical thinking", "programming basics", "attention to detail", "problem solving"],
        "careers": ["Cybersecurity Analyst", "Ethical Hacker", "Security Engineer", "SOC Analyst", "Digital Forensics Expert"],
        "degrees": "B.Tech (Cybersecurity) / B.Sc. Cyber / BCA",
        "exams": ["JEE Main", "CUET", "University-specific cyber programs"],
    },
    "cloud": {
        "label": "Cloud Computing & DevOps",
        "category": "it",
        "skills": ["programming basics", "problem solving", "logical thinking", "communication"],
        "careers": ["Cloud Architect", "DevOps Engineer", "Cloud Engineer", "Site Reliability Engineer", "Solutions Architect"],
        "degrees": "B.Tech / BCA / B.Sc. IT + cloud certifications",
        "exams": ["JEE Main", "CUET", "Certification-based entry (AWS/Azure)"],
    },
    "finance": {
        "label": "Finance & Accounting",
        "category": "finance",
        "skills": ["math", "analytical thinking", "communication", "attention to detail"],
        "careers": ["Investment Banker", "Chartered Accountant", "Financial Analyst", "Risk Manager", "Wealth Manager"],
        "degrees": "B.Com / BBA (Finance) / CA or CFA track",
        "exams": ["CUET", "IPMAT / SET", "CA Foundation (after class 12)"],
    },
    "government": {
        "label": "Government & Civil Services",
        "category": "gov",
        "skills": ["reading", "memory", "analytical thinking", "communication"],
        "careers": ["IAS Officer", "IPS Officer", "IFS Officer", "Civil Services (SSC/State PSC)", "Defence Officer"],
        "degrees": "Any bachelor's degree + UPSC / State PSC / SSC prep",
        "exams": ["UPSC CSE", "SSC CGL", "State PSC", "NDA", "CDS"],
    },
    "animation": {
        "label": "Animation & VFX",
        "category": "creative",
        "skills": ["creativity", "drawing", "visual thinking", "observation"],
        "careers": ["2D/3D Animator", "VFX Artist", "Game Designer", "Motion Designer", "Character Artist"],
        "degrees": "B.Des (Animation) / B.Sc. Animation / VFX diploma",
        "exams": ["NID DAT", "NIFT entrance", "UCEED / NATA", "Animation institute tests"],
    },
    "aviation": {
        "label": "Aviation & Pilot Training",
        "category": "aviation",
        "keywords": ["pilot", "aviation", "flying", "airline", "dgca", "aircraft", "air force", "commercial pilot", "cpl", "helicopter"],
        "skills": ["math", "physics", "alertness", "communication", "discipline"],
        "careers": ["Commercial Pilot", "Airline Pilot", "Flight Instructor", "Air Traffic Controller", "Aviation Engineer"],
        "degrees": "CPL (Commercial Pilot Licence) via DGCA-approved FTO, or B.Sc. Aviation",
        "exams": ["DGCA CPL exams (5 papers)", "NDA (Air Force - flying branch)", "IGRUA / FTO entrance", "CDS"],
    },
    "education": {
        "label": "Education & Teaching",
        "category": "education",
        "keywords": ["teacher", "teaching", "education", "professor", "lecturer", "tutor", "school", "b.ed", "ctet", "tet", "mentor", "educator"],
        "skills": ["communication", "patience", "empathy", "subject knowledge"],
        "careers": ["School Teacher", "Lecturer / Professor", "Special Educator", "Curriculum Designer", "Education Consultant"],
        "degrees": "B.Ed / B.A B.Ed / B.Sc B.Ed, or D.El.Ed",
        "exams": ["CTET", "State TET", "D.El.Ed entrance", "UGC-NET (Lectureship)"],
    },
}

NEW_COLLEGES = [
    {"name": "AIIMS New Delhi", "location": "New Delhi, India", "fields": ["medical"], "type": "Public", "annual_fee": 10000, "currency": "INR", "rating": 9.8, "degrees": ["MBBS", "MD"]},
    {"name": "Christian Medical College Vellore", "location": "Vellore, India", "fields": ["medical"], "type": "Private", "annual_fee": 100000, "currency": "INR", "rating": 9.5, "degrees": ["MBBS", "MD", "B.Sc. Nursing"]},
    {"name": "JIPMER Puducherry", "location": "Puducherry, India", "fields": ["medical"], "type": "Public", "annual_fee": 10000, "currency": "INR", "rating": 9.4, "degrees": ["MBBS", "MD"]},
    {"name": "Maulana Azad Medical College", "location": "New Delhi, India", "fields": ["medical"], "type": "Public", "annual_fee": 50000, "currency": "INR", "rating": 9.3, "degrees": ["MBBS", "MD"]},
    {"name": "King George's Medical University", "location": "Lucknow, India", "fields": ["medical"], "type": "Public", "annual_fee": 100000, "currency": "INR", "rating": 8.9, "degrees": ["MBBS", "BDS", "MD"]},
    {"name": "National Law University Delhi", "location": "New Delhi, India", "fields": ["law"], "type": "Public", "annual_fee": 250000, "currency": "INR", "rating": 9.5, "degrees": ["BA LLB", "LLM"]},
    {"name": "NALSAR University of Law", "location": "Hyderabad, India", "fields": ["law"], "type": "Public", "annual_fee": 300000, "currency": "INR", "rating": 9.3, "degrees": ["BA LLB", "LLM"]},
    {"name": "Gujarat National Law University", "location": "Gandhinagar, India", "fields": ["law"], "type": "Public", "annual_fee": 300000, "currency": "INR", "rating": 9.1, "degrees": ["BA LLB", "LLM"]},
    {"name": "Symbiosis Law School", "location": "Pune, India", "fields": ["law"], "type": "Private", "annual_fee": 500000, "currency": "INR", "rating": 8.7, "degrees": ["BA LLB", "LLM"]},
    {"name": "IIIT Hyderabad", "location": "Hyderabad, India", "fields": ["software", "ai", "cybersecurity"], "type": "Public", "annual_fee": 450000, "currency": "INR", "rating": 9.2, "degrees": ["B.Tech", "M.Tech"]},
    {"name": "VIT Vellore", "location": "Vellore, India", "fields": ["software", "ai", "cybersecurity"], "type": "Private", "annual_fee": 190000, "currency": "INR", "rating": 8.8, "degrees": ["B.Tech", "M.Tech"]},
    {"name": "PES University", "location": "Bengaluru, India", "fields": ["software", "ai", "cybersecurity"], "type": "Private", "annual_fee": 300000, "currency": "INR", "rating": 8.7, "degrees": ["B.Tech", "M.Tech"]},
    {"name": "Manipal Institute of Technology", "location": "Manipal, India", "fields": ["software", "engineering", "ai"], "type": "Private", "annual_fee": 350000, "currency": "INR", "rating": 8.5, "degrees": ["B.Tech", "M.Tech"]},
    {"name": "SRM Institute of Science and Technology", "location": "Chennai, India", "fields": ["software", "ai", "cloud"], "type": "Private", "annual_fee": 250000, "currency": "INR", "rating": 8.2, "degrees": ["B.Tech", "BCA", "M.Tech"]},
    {"name": "Chandigarh University", "location": "Chandigarh, India", "fields": ["software", "ai", "cybersecurity", "cloud"], "type": "Private", "annual_fee": 220000, "currency": "INR", "rating": 8.3, "degrees": ["B.Tech", "BCA", "M.Tech"]},
    {"name": "Lovely Professional University", "location": "Jalandhar, India", "fields": ["software", "ai", "cloud", "design"], "type": "Private", "annual_fee": 200000, "currency": "INR", "rating": 8.0, "degrees": ["B.Tech", "BCA", "B.Des"]},
    {"name": "Christ University", "location": "Bengaluru, India", "fields": ["software", "business", "arts"], "type": "Private", "annual_fee": 180000, "currency": "INR", "rating": 8.4, "degrees": ["BCA", "BBA", "BA"]},
    {"name": "Shri Ram College of Commerce", "location": "New Delhi, India", "fields": ["business", "finance"], "type": "Public", "annual_fee": 30000, "currency": "INR", "rating": 9.5, "degrees": ["B.Com (Hons)", "BA (Eco)"]},
    {"name": "Hindu College", "location": "New Delhi, India", "fields": ["arts", "business", "finance", "science"], "type": "Public", "annual_fee": 30000, "currency": "INR", "rating": 9.3, "degrees": ["BA", "B.Com", "B.Sc"]},
    {"name": "IIM Indore", "location": "Indore, India", "fields": ["business", "finance"], "type": "Public", "annual_fee": 700000, "currency": "INR", "rating": 9.1, "degrees": ["IPM", "MBA"]},
    {"name": "NMIMS", "location": "Mumbai, India", "fields": ["business", "finance", "arts"], "type": "Private", "annual_fee": 500000, "currency": "INR", "rating": 8.8, "degrees": ["BBA", "BMS", "MBA"]},
    {"name": "Symbiosis International University", "location": "Pune, India", "fields": ["business", "law"], "type": "Private", "annual_fee": 450000, "currency": "INR", "rating": 8.6, "degrees": ["BBA", "BA LLB", "MBA"]},
    {"name": "National Institute of Design", "location": "Ahmedabad, India", "fields": ["design"], "type": "Public", "annual_fee": 250000, "currency": "INR", "rating": 9.6, "degrees": ["B.Des", "M.Des"]},
    {"name": "Srishti Manipal Institute of Art, Design & Technology", "location": "Bengaluru, India", "fields": ["design", "animation"], "type": "Private", "annual_fee": 500000, "currency": "INR", "rating": 8.3, "degrees": ["B.Des", "M.Des"]},
    {"name": "Whistling Woods International", "location": "Mumbai, India", "fields": ["animation", "design"], "type": "Private", "annual_fee": 600000, "currency": "INR", "rating": 8.4, "degrees": ["BA", "MA in Filmmaking/Animation"]},
    {"name": "Industrial Design Centre (IDC), IIT Bombay", "location": "Mumbai, India", "fields": ["design", "engineering"], "type": "Public", "annual_fee": 200000, "currency": "INR", "rating": 9.4, "degrees": ["B.Des", "M.Des"]},
    {"name": "NIFT New Delhi", "location": "New Delhi, India", "fields": ["design"], "type": "Public", "annual_fee": 300000, "currency": "INR", "rating": 9.0, "degrees": ["B.Des", "M.Des"]},
    {"name": "Footwear Design & Development Institute (FDDI)", "location": "Noida, India", "fields": ["design"], "type": "Public", "annual_fee": 150000, "currency": "INR", "rating": 8.5, "degrees": ["B.Des", "MBA"]},
    {"name": "National Defence Academy", "location": "Pune, India", "fields": ["government"], "type": "Public", "annual_fee": 100000, "currency": "INR", "rating": 9.2, "degrees": ["B.Sc / B.Tech via NDA"]},
    {"name": "St. Stephen's College", "location": "New Delhi, India", "fields": ["arts", "science", "business"], "type": "Public", "annual_fee": 20000, "currency": "INR", "rating": 9.3, "degrees": ["BA", "B.Sc"]},
    {"name": "Indira Gandhi Rashtriya Uran Akademi (IGRUA)", "location": "Rae Bareli, India", "fields": ["aviation"], "type": "Public", "annual_fee": 2500000, "currency": "INR", "rating": 8.9, "degrees": ["CPL", "B.Sc. Aviation"]},
    {"name": "CAE Gondia (National Flying Training Institute)", "location": "Gondia, India", "fields": ["aviation"], "type": "Private", "annual_fee": 4200000, "currency": "INR", "rating": 8.7, "degrees": ["CPL", "Type Rating"]},
    {"name": "Bombay Flying Club", "location": "Mumbai, India", "fields": ["aviation"], "type": "Private", "annual_fee": 3800000, "currency": "INR", "rating": 8.0, "degrees": ["CPL"]},
    {"name": "Rajiv Gandhi Aviation Academy", "location": "Hyderabad, India", "fields": ["aviation"], "type": "Private", "annual_fee": 3500000, "currency": "INR", "rating": 8.2, "degrees": ["CPL", "ATPL"]},
    {"name": "Hindustan Institute of Engineering Technology (Aviation)", "location": "Chennai, India", "fields": ["aviation", "engineering"], "type": "Private", "annual_fee": 2800000, "currency": "INR", "rating": 8.1, "degrees": ["B.Sc. Aviation", "CPL"]},
    {"name": "Indira Gandhi Institute of Aeronautics", "location": "Coimbatore, India", "fields": ["aviation"], "type": "Private", "annual_fee": 3000000, "currency": "INR", "rating": 7.9, "degrees": ["B.Sc. Aviation", "CPL"]},
    {"name": "University of Delhi (B.El.Ed / B.Ed)", "location": "New Delhi, India", "fields": ["education", "arts"], "type": "Public", "annual_fee": 20000, "currency": "INR", "rating": 9.0, "degrees": ["B.El.Ed", "B.Ed", "MA"]},
    {"name": "IGNOU (B.Ed)", "location": "New Delhi, India", "fields": ["education", "arts"], "type": "Public", "annual_fee": 25000, "currency": "INR", "rating": 8.6, "degrees": ["B.Ed", "M.Ed"]},
    {"name": "Jamia Millia Islamia (B.Ed)", "location": "New Delhi, India", "fields": ["education", "arts"], "type": "Public", "annual_fee": 40000, "currency": "INR", "rating": 8.7, "degrees": ["B.Ed", "M.Ed"]},
    {"name": "Lady Irwin College (B.El.Ed)", "location": "New Delhi, India", "fields": ["education", "arts"], "type": "Public", "annual_fee": 30000, "currency": "INR", "rating": 8.8, "degrees": ["B.El.Ed"]},
    {"name": "Christ University (B.Ed)", "location": "Bengaluru, India", "fields": ["education", "arts"], "type": "Private", "annual_fee": 120000, "currency": "INR", "rating": 8.4, "degrees": ["B.Ed", "M.Ed"]},
    {"name": "Amity University (B.Ed)", "location": "Noida, India", "fields": ["education", "arts"], "type": "Private", "annual_fee": 150000, "currency": "INR", "rating": 8.0, "degrees": ["B.Ed", "M.Ed"]},
    {"name": "Fergusson College", "location": "Pune, India", "fields": ["arts", "government", "science"], "type": "Public", "annual_fee": 40000, "currency": "INR", "rating": 8.6, "degrees": ["BA", "B.Sc"]},
    {"name": "Hansraj College", "location": "New Delhi, India", "fields": ["arts", "government", "science"], "type": "Public", "annual_fee": 25000, "currency": "INR", "rating": 8.8, "degrees": ["BA", "B.Sc"]},
    {"name": "Lady Shri Ram College for Women", "location": "New Delhi, India", "fields": ["arts", "government", "business"], "type": "Public", "annual_fee": 30000, "currency": "INR", "rating": 8.9, "degrees": ["BA", "B.Com"]},
]

NEW_SCHOLARSHIPS = [
    {"name": "AICTE PG Scholarship (GATE)", "field": "engineering", "eligibility": "GATE-qualified postgraduate students in engineering", "amount": "31,000 INR/month (approx)", "link": "https://www.aicte-india.org", "category": "National"},
    {"name": "KVPY (Kishore Vaigyanik Protsahan Yojana)", "field": "science", "eligibility": "Class 11/12 students with strong science scores", "amount": "5,000-8,000 INR/month fellowship", "link": "https://www.kvpy.org.in", "category": "National"},
    {"name": "CBSE Merit Scholarship", "field": "all", "eligibility": "CBSE board toppers in Class 10/12, family income under 4.5L", "amount": "500 INR/month", "link": "https://www.cbse.gov.in", "category": "National"},
    {"name": "UGC NET JRF", "field": "all", "eligibility": "Qualify UGC-NET for PhD or lectureship", "amount": "37,000 INR/month fellowship", "link": "https://ugcnet.nta.nic.in", "category": "National"},
    {"name": "National Talent Search Examination (NTSE)", "field": "all", "eligibility": "Class 10 students, mental ability + scholastic test", "amount": "1,250 INR/month (Class 11-12)", "link": "https://ncert.nic.in", "category": "National"},
    {"name": "Prime Minister's Research Fellowship (PMRF)", "field": "engineering", "eligibility": "B.Tech/M.Tech graduates pursuing PhD", "amount": "70,000-80,000 INR/month", "link": "https://pmrf.in", "category": "National"},
    {"name": "INSPIRE Fellowship (DST)", "field": "science", "eligibility": "B.Sc/M.Sc students on research track", "amount": "Stipend + research grant", "link": "https://www.inspire-dst.gov.in", "category": "National"},
    {"name": "National Fellowship for OBC Students", "field": "all", "eligibility": "OBC students for higher education", "amount": "Full tuition + monthly stipend", "link": "https://www.ugc.gov.in", "category": "National"},
    {"name": "National Fellowship for Persons with Disabilities", "field": "all", "eligibility": "Students with disability pursuing research", "amount": "Stipend + contingency grant", "link": "https://www.ugc.gov.in", "category": "National"},
    {"name": "AICTE Doctoral Fellowship", "field": "engineering", "eligibility": "PhD in engineering/technology (AICTE)", "amount": "Stipend + contingency", "link": "https://www.aicte-india.org", "category": "National"},
    {"name": "Ministry of Tribal Affairs Central Scholarship", "field": "all", "eligibility": "ST students for higher education", "amount": "Full fee + stipend", "link": "https://tribal.nic.in", "category": "National"},
    {"name": "NMDFC Scholarship (Minority Affairs)", "field": "all", "eligibility": "Minority community students, income under 2.5L", "amount": "Up to 20,000 INR/year", "link": "https://www.minorityaffairs.gov.in", "category": "National"},
    {"name": "ICMR Junior Research Fellowship", "field": "medical", "eligibility": "Medical/science graduates for research", "amount": "Stipend + contingency", "link": "https://www.icmr.gov.in", "category": "National"},
    {"name": "ICSSR Doctoral Fellowship", "field": "arts", "eligibility": "Social science PhD students", "amount": "Stipend + contingency", "link": "https://icssr.org", "category": "National"},
    {"name": "CCRT Talent Search Scholarship", "field": "arts", "eligibility": "Young talents in arts and culture", "amount": "Up to 1,500 INR/month", "link": "https://ccrtindia.gov.in", "category": "National"},
    {"name": "ICAI Merit-cum-Means Scholarship", "field": "finance", "eligibility": "CA Foundation students in need", "amount": "Fee support", "link": "https://www.icai.org", "category": "National"},
    {"name": "Dr. Ambedkar Post-Matric Scholarship", "field": "all", "eligibility": "SC students for higher education", "amount": "Full fee + stipend", "link": "https://socialjustice.gov.in", "category": "National"},
    {"name": "Andhra Pradesh Post-Matric Scholarship", "field": "all", "eligibility": "Resident students of AP in higher education", "amount": "Up to 20,000 INR/year", "link": "https://www.nsp.gov.in", "category": "State"},
    {"name": "Telangana Post-Matric Scholarship", "field": "all", "eligibility": "Resident students of Telangana in higher education", "amount": "Up to 20,000 INR/year", "link": "https://www.nsp.gov.in", "category": "State"},
    {"name": "Madhya Pradesh Post-Matric Scholarship", "field": "all", "eligibility": "Resident students of MP in higher education", "amount": "Up to 20,000 INR/year", "link": "https://scholarshipportal.mp.nic.in", "category": "State"},
    {"name": "Bihar Post-Matric Scholarship", "field": "all", "eligibility": "Resident students of Bihar in higher education", "amount": "Up to 20,000 INR/year", "link": "https://www.nsp.gov.in", "category": "State"},
    {"name": "Assam Post-Matric Scholarship", "field": "all", "eligibility": "Resident students of Assam in higher education", "amount": "Up to 20,000 INR/year", "link": "https://www.nsp.gov.in", "category": "State"},
    {"name": "Punjab Post-Matric Scholarship", "field": "all", "eligibility": "Resident students of Punjab in higher education", "amount": "Up to 20,000 INR/year", "link": "https://www.nsp.gov.in", "category": "State"},
    {"name": "Haryana Post-Matric Scholarship", "field": "all", "eligibility": "Resident students of Haryana in higher education", "amount": "Up to 20,000 INR/year", "link": "https://www.nsp.gov.in", "category": "State"},
    {"name": "Odisha Post-Matric Scholarship", "field": "all", "eligibility": "Resident students of Odisha in higher education", "amount": "Up to 20,000 INR/year", "link": "https://www.nsp.gov.in", "category": "State"},
    {"name": "Chhattisgarh Post-Matric Scholarship", "field": "all", "eligibility": "Resident students of Chhattisgarh in higher education", "amount": "Up to 20,000 INR/year", "link": "https://www.nsp.gov.in", "category": "State"},
    {"name": "Jharkhand Post-Matric Scholarship", "field": "all", "eligibility": "Resident students of Jharkhand in higher education", "amount": "Up to 20,000 INR/year", "link": "https://www.nsp.gov.in", "category": "State"},
    {"name": "Goa Higher Education Scholarship", "field": "all", "eligibility": "Resident students of Goa in higher education", "amount": "Up to 15,000 INR/year", "link": "https://www.nsp.gov.in", "category": "State"},
    {"name": "Himachal Pradesh Medhavi Chhattar Yojana", "field": "all", "eligibility": "Meritorious students of Himachal Pradesh", "amount": "Up to 20,000 INR/year", "link": "https://himkosh.hp.gov.in", "category": "State"},
    {"name": "Swami Vivekananda Scholarship (MP)", "field": "all", "eligibility": "Merit-cum-means students of Madhya Pradesh", "amount": "Up to 20,000 INR/year", "link": "https://scholarshipportal.mp.nic.in", "category": "State"},
    {"name": "Google Women Techmakers Scholarship", "field": "software", "eligibility": "Women in CS/engineering with leadership", "amount": "5,000 USD + retreat", "link": "https://www.womentechmakers.com", "category": "Private"},
    {"name": "Grace Hopper Celebration Scholarship (AnitaB)", "field": "software", "eligibility": "Women in tech attending GHC", "amount": "Conference + travel grant", "link": "https://ghc.anitab.org", "category": "Private"},
    {"name": "Adobe Women-in-Technology Scholarship", "field": "ai", "eligibility": "Female students in computing/engineering", "amount": "Up to 10,000 USD", "link": "https://research.adobe.com/scholarship", "category": "Private"},
    {"name": "Infosys Foundation Scholarships", "field": "all", "eligibility": "Merit-cum-means, underprivileged students", "amount": "Up to 100% of fees", "link": "https://www.infosys.com", "category": "Private"},
    {"name": "ICICI Foundation for Inclusive Growth", "field": "all", "eligibility": "Students from rural/low-income families", "amount": "Up to 50,000 INR/year", "link": "https://www.icicifoundation.org", "category": "Private"},
    {"name": "HDFC Bank Parivartan ECS Scholarship", "field": "all", "eligibility": "Class 11-12 / UG students, income under 2.5L", "amount": "Up to 25,000 INR/year", "link": "https://www.hdfcbank.com", "category": "Private"},
    {"name": "Axis Bank Foundation Scholarship", "field": "all", "eligibility": "Meritorious students with financial need", "amount": "Fee support", "link": "https://www.axisbankfoundation.org", "category": "Private"},
    {"name": "Sitaram Jindal Foundation Scholarship", "field": "all", "eligibility": "Meritorious students, income under 1.5L", "amount": "Up to 15,000 INR/year", "link": "https://www.sitaramjindalfoundation.org", "category": "Private"},
    {"name": "Lady Meherbai D. Tata Scholarship", "field": "all", "eligibility": "Indian women for higher studies abroad", "amount": "Varies", "link": "https://www.dorabjitatatrust.org", "category": "Private"},
    {"name": "K.C. Mahindra Education Trust Scholarship", "field": "engineering", "eligibility": "Merit-cum-need for engineering/tech", "amount": "Up to 1L INR/year", "link": "https://www.kcmahindra.org", "category": "Private"},
    {"name": "L&T Engineering Scholarships", "field": "engineering", "eligibility": "Engineering students in final years", "amount": "Up to 75,000 INR", "link": "https://www.larsentoubro.com", "category": "Private"},
    {"name": "(ISC)² Women in Cybersecurity Scholarship", "field": "cybersecurity", "eligibility": "Women pursuing cybersecurity degrees", "amount": "Up to 5,000 USD", "link": "https://www.isc2.org", "category": "Private"},
    {"name": "EC-Council CyberScholarship", "field": "cybersecurity", "eligibility": "Students pursuing cybersecurity education", "amount": "Free training + cert exam", "link": "https://www.eccouncil.org", "category": "Private"},
    {"name": "Microsoft Research PhD Fellowship", "field": "ai", "eligibility": "PhD students in computing research", "amount": "Tuition + stipend", "link": "https://www.microsoft.com", "category": "Private"},
    {"name": "Wipro Scholars Programme", "field": "software", "eligibility": "Meritorious engineering students", "amount": "Up to 90% fee support", "link": "https://www.wipro.com", "category": "Private"},
    {"name": "Lady Tata Memorial Trust Scholarship", "field": "medical", "eligibility": "Research in blood-related diseases", "amount": "Varies", "link": "https://www.ladytatatrust.org", "category": "Private"},
    {"name": "Toonz Animation Academy Scholarship", "field": "animation", "eligibility": "Animation course aspirants", "amount": "Up to 50% fee waiver", "link": "https://www.toonz.co", "category": "Private"},
    {"name": "AWS Educate Cloud Scholarship", "field": "cloud", "eligibility": "Students learning AWS cloud fundamentals", "amount": "Free learning credits + courses", "link": "https://aws.amazon.com/education/awseducate", "category": "Private"},
    {"name": "Australia Awards Scholarship", "field": "all", "eligibility": "Study in Australia, return to home country", "amount": "Full tuition + living", "link": "https://www.australiaawards.gov.au", "category": "International"},
    {"name": "MEXT Scholarship (Japan)", "field": "all", "eligibility": "Japanese government scholarship for UG/PG", "amount": "Tuition + stipend + airfare", "link": "https://www.studyinjapan.go.jp", "category": "International"},
    {"name": "New Zealand Scholarships", "field": "all", "eligibility": "Full tertiary study in New Zealand", "amount": "Tuition + stipend", "link": "https://www.nzscholarships.com", "category": "International"},
    {"name": "Clarendon Fund (Oxford)", "field": "all", "eligibility": "Graduate study at Oxford", "amount": "Full tuition + stipend", "link": "https://www.ox.ac.uk/clarendon", "category": "International"},
    {"name": "ETH Zurich Excellence Scholarship", "field": "science", "eligibility": "Outstanding students at ETH Zurich", "amount": "CHF 11,000/year + fee waiver", "link": "https://ethz.ch", "category": "International"},
    {"name": "TU Delft Excellence Scholarship", "field": "engineering", "eligibility": "Non-EU students at TU Delft", "amount": "Full or partial tuition", "link": "https://www.tudelft.nl", "category": "International"},
    {"name": "KAIST Undergraduate Scholarship", "field": "engineering", "eligibility": "International students at KAIST", "amount": "Tuition + living allowance", "link": "https://www.kaist.ac.kr", "category": "International"},
    {"name": "Swiss Government Excellence Scholarship", "field": "all", "eligibility": "Postgraduate researchers and scholars", "amount": "Monthly stipend + costs", "link": "https://www.sbfi.admin.ch", "category": "International"},
    {"name": "Orange Tulip Scholarship", "field": "all", "eligibility": "Students studying in the Netherlands", "amount": "Varies by institution", "link": "https://www.orangetulip.nl", "category": "International"},
    {"name": "Aga Khan Foundation International Scholarship", "field": "all", "eligibility": "Postgraduate students in need", "amount": "Loan-grant combination", "link": "https://www.akdn.org", "category": "International"},
    {"name": "CFA Institute Access Scholarship", "field": "finance", "eligibility": "CFA candidates in financial need", "amount": "Reduced exam fee", "link": "https://www.cfainstitute.org", "category": "International"},
    {"name": "Society of Women Engineers (SWE) Scholarships", "field": "engineering", "eligibility": "Women in engineering", "amount": "Up to 15,000 USD", "link": "https://swe.org", "category": "International"},
    {"name": "Vanier Canada Graduate Scholarship", "field": "science", "eligibility": "PhD students at Canadian universities", "amount": "50,000 CAD/year for 3 years", "link": "https://vanier.gc.ca", "category": "International"},
    {"name": "D&AD New Blood Awards", "field": "design", "eligibility": "Young creatives worldwide", "amount": "Global placement + prizes", "link": "https://www.dandad.org", "category": "International"},
    {"name": "IGRUA Merit Scholarship", "field": "aviation", "eligibility": "Merit-based fee concession at IGRUA", "amount": "Up to 50% fee concession", "link": "https://www.igrua.gov.in", "category": "National"},
    {"name": "CAE Aviation Training Scholarship", "field": "aviation", "eligibility": "Cadet pilot trainees at CAE Gondia", "amount": "Partial training fee support", "link": "https://www.caegondia.com", "category": "Private"},
    {"name": "ICAO Women in Aviation Training Scholarships", "field": "aviation", "eligibility": "Women pursuing pilot training", "amount": "Training + licensing support", "link": "https://www.icao.int", "category": "International"},
    {"name": "Women in Aviation International (WAI) Scholarships", "field": "aviation", "eligibility": "Women pursuing aviation careers", "amount": "Up to full training support", "link": "https://www.wai.org", "category": "International"},
    {"name": "Bombay Flying Club Training Assistance", "field": "aviation", "eligibility": "Cadets at Bombay Flying Club with financial need", "amount": "Fee assistance", "link": "https://www.bombayflyingclub.com", "category": "Private"},
    {"name": "National Foundation for Teachers' Welfare (NFTW) Scholarship", "field": "education", "eligibility": "Children of school teachers", "amount": "Up to 20,000 INR/year", "link": "https://www.nftw.gov.in", "category": "National"},
    {"name": "B.Ed Post-Matric Scholarship (NSP)", "field": "education", "eligibility": "SC/ST/OBC students pursuing B.Ed", "amount": "Full fee + stipend", "link": "https://www.nsp.gov.in", "category": "National"},
    {"name": "Teach For India Fellowship", "field": "education", "eligibility": "College graduates committed to teaching for 2 years", "amount": "Stipend + training", "link": "https://www.teachforindia.org", "category": "Private"},
    {"name": "Azim Premji University Education Fellowship", "field": "education", "eligibility": "Aspirants in education and teaching", "amount": "Fellowship + mentorship", "link": "https://azimpremjiuniversity.edu.in", "category": "Private"},
    {"name": "Commonwealth Master's Scholarships (Education)", "field": "education", "eligibility": "Graduates for teacher education in the UK", "amount": "Full tuition + living", "link": "https://cscuk.fcdo.gov.uk", "category": "International"},
    {"name": "Delhi CM Civil Services Aspirant Scheme", "field": "government", "eligibility": "UPSC aspirants residing in Delhi", "amount": "Coaching fee reimbursement", "link": "https://delhi.gov.in", "category": "State"},
    {"name": "Uttar Pradesh Civil Services Preparatory Scholarship", "field": "government", "eligibility": "UPSC/State PSC aspirants of Uttar Pradesh", "amount": "Up to 50,000 INR", "link": "https://up.gov.in", "category": "State"},
    {"name": "Bihar Civil Services Aspirant Scheme", "field": "government", "eligibility": "UPSC/State PSC aspirants of Bihar", "amount": "Coaching support", "link": "https://state.bihar.gov.in", "category": "State"},
    {"name": "Rajasthan CM UPSC Coaching Scheme", "field": "government", "eligibility": "Civil services aspirants of Rajasthan", "amount": "Up to 100% coaching support", "link": "https://rajasthan.gov.in", "category": "State"},
]


def compose_resources(category, extras):
    base = CAT_RES[category]
    merged = {}
    for level in ("basics", "intermediate", "advanced"):
        seen = set()
        items = []
        for item in base[level] + extras.get(level, []):
            if item["name"] not in seen:
                seen.add(item["name"])
                items.append(item)
        merged[level] = items
    return merged


def main():
    with open(DATA_PATH, encoding="utf-8") as f:
        data = json.load(f)

    for key, meta in FIELD_META.items():
        entry = data["fields"].setdefault(key, {})
        entry["label"] = meta["label"]
        entry["category"] = meta["category"]
        if "keywords" in meta:
            entry["keywords"] = meta["keywords"]
        entry["skills"] = meta["skills"]
        entry["careers"] = meta["careers"]
        entry["degrees"] = meta["degrees"]
        entry["exams"] = meta["exams"]
        entry["resources"] = compose_resources(meta["category"], EXTRA_RES.get(key, {}))

    existing_college_names = {c["name"] for c in data["colleges"]}
    for c in NEW_COLLEGES:
        if c["name"] not in existing_college_names:
            data["colleges"].append(c)
            existing_college_names.add(c["name"])

    existing_scholarship_names = {s["name"] for s in data["scholarships"]}
    for s in NEW_SCHOLARSHIPS:
        if s["name"] not in existing_scholarship_names:
            data["scholarships"].append(s)
            existing_scholarship_names.add(s["name"])

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()

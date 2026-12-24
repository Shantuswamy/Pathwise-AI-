# -*- coding: utf-8 -*-
"""
EMMA Pro Agent - local simulated AI career mentor.
Rule-based intent engine. No external APIs. Pure Python.
"""
import json
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE, "data", "career_data.json")


def _load():
    with open(DATA_PATH, encoding="utf-8") as f:
        return json.load(f)


FIELD_ALIASES = {
    "software": ["software", "coding", "programming", "computer science", "cs", "developer", "it"],
    "engineering": ["engineering", "mechanical", "civil", "electrical", "aerospace", "mech"],
    "medical": ["medical", "doctor", "mbbs", "medicine", "healthcare", "nursing", "neet", "surgeon"],
    "business": ["business", "commerce", "marketing", "management", "entrepreneur", "startup", "bba", "mba"],
    "finance": ["finance", "banking", "ca", "chartered accountant", "investment", "wealth", "stock"],
    "design": ["design", "ui", "ux", "graphic", "creative", "fashion", "interior"],
    "animation": ["animation", "vfx", "3d", "game design", "gaming", "film making", "cinema"],
    "law": ["law", "lawyer", "legal", "advocate", "clat", "nlu"],
    "government": ["government", "upsc", "ias", "ips", "civil service", "defence", "nda", "ssc", "police"],
    "ai": ["ai", "artificial intelligence", "machine learning", "data science", "ml", "deep learning", "chatgpt"],
    "cybersecurity": ["cyber", "security", "hacking", "hacker", "ethical"],
    "cloud": ["cloud", "aws", "azure", "devops", "kubernetes"],
    "science": ["science", "physics", "chemistry", "research", "space", "biotech", "scientist"],
    "arts": ["arts", "humanities", "history", "psychology", "journalism", "writing"],
    "aviation": ["pilot", "aviation", "flying", "airline", "dgca", "cpl", "aircraft", "helicopter"],
    "education": ["teacher", "teaching", "education", "professor", "lecturer", "tutor", "b.ed", "ctet", "school"],
}

EXAM_KEYWORDS = {
    "jee": "JEE Main / JEE Advanced", "neet": "NEET-UG", "kcet": "KCET", "comedk": "COMEDK",
    "mht": "MHT CET", "wbjee": "WBJEE", "tnea": "TNEA", "eamcet": "AP/TS EAMCET", "cuet": "CUET",
    "clat": "CLAT", "ailet": "AILET", "nift": "NIFT Entrance", "nid": "NID DAT", "uceed": "UCEED",
    "nda": "NDA", "cds": "CDS", "ssc": "SSC CGL", "upsc": "UPSC CSE", "gate": "GATE", "cat": "CAT",
    "banking": "IBPS / SBI PO", "ipmat": "IPMAT",
}

PATH_SUMMARIES = {
    "ai": "The fastest-growing field in India. Study Python, statistics and machine learning. Build projects, contribute to open source, and do internships at product companies. AI engineers with 2-4 years experience earn 15-40 LPA.",
    "cybersecurity": "India's digital push has made security a national priority. Start with networking and Linux, earn TryHackMe/CompTIA badges, then target CEH/OSCP. Cybersecurity analysts earn 6-20 LPA with explosive demand.",
    "cloud": "Every company is moving to AWS, Azure or GCP. Learn fundamentals, earn the Cloud Practitioner then Associate Architect certs, and master DevOps tools. Cloud engineers start at 6 LPA and grow fast.",
    "government": "A stable, respected path. For UPSC, read newspapers daily, study NCERTs thoroughly, and write one answer daily. Clear NDA/SSC as stepping stones. IAS/IPS offer prestige, security and meaningful impact.",
    "animation": "India's animation and gaming industry is booming with the AVGC policy push. Master Blender, Maya or After Effects, build a killer ArtStation portfolio, and target studios in Mumbai, Bengaluru and Kochi.",
    "software": "The classic tech path. Master one language deeply, learn data structures and algorithms, build real projects and crack internships. Freshers at top product companies start at 8-25 LPA.",
    "engineering": "Beyond degrees, build hands-on skills. Join robotics/automation clubs, do internships in manufacturing or core companies, and complement with certifications. Core engineers earn 4-12 LPA early career.",
    "medical": "A long but noble road. NEET-UG clears your MBBS seat. Specialize in high-demand areas like radiology, oncology or cardiology. Doctors are respected and earn 8-50+ LPA over time.",
    "finance": "The money of India flows through finance. CA, CFA and investment banking are elite tracks. Strong math + internships at firms like the Big 4. Early salaries 6-15 LPA with exponential growth.",
    "design": "Design is India's new language. Build a portfolio that shows process, not just pretty screens. Master Figma, run user research, and target product companies. UX designers earn 5-18 LPA.",
    "law": "Law is influence. Crack CLAT for an NLU, join moot courts, and intern with top firms or judges. Corporate lawyers and litigation experts both command 8-30 LPA.",
    "science": "Curiosity is the currency. Do research internships, publish early, and aim for IISc/IISER. Scientists in biotech and space research are India's pride and earn well with grants.",
    "arts": "Humanities thinkers lead policy, media and education. Combine writing/psychology with data skills to stay relevant. Journalists, psychologists and professors earn 4-12 LPA with deep impact.",
    "aviation": "Aviation is a disciplined, high-reward track. Clear DGCA ground-school theory, get a CPL from an approved flying school, build hours, and join an airline as a first officer. Pilots can earn 12-50+ LPA with seniority.",
    "education": "Teaching is influence at scale. Earn B.Ed and clear CTET/TET for school roles, or UGC-NET for college lecturing. Great teachers are always in demand - in classrooms, edtech and curriculum design.",
    "software": "See AI & Software paths for the complete tech roadmap.",
}


def _detect_field(message):
    m = message.lower()
    best, best_score = None, 0
    for field, keys in FIELD_ALIASES.items():
        score = sum(1 for k in keys if k in m)
        if score > best_score:
            best, best_score = field, score
    return best if best_score else None


def _find_exam(message):
    m = message.lower()
    for key, label in EXAM_KEYWORDS.items():
        if key in m:
            return label
    return None


def _reply_exam(label):
    data = _load()
    for e in data.get("exams", []):
        if e["name"].lower().startswith(label.lower().split(" ")[0]) or label.split(" ")[0].lower() in e["name"].lower():
            return (
                f"{e['name']} - {e['month']}\n"
                f"Level: {e['level']}\n"
                f"Eligibility: {e['eligibility']}\n"
                f"{e['info']}\n\n"
                f"Tip: start 9-12 months ahead, finish syllabus by month 6, then go mock-heavy. Consistency beats intensity."
            )
    return f"{label} is a key Indian entrance exam. Tip: mark its official site for dates, and build a revision-and-mocks cycle early."


def _reply_scholarships(message):
    data = _load()
    field = _detect_field(message)
    pool = [s for s in data["scholarships"] if s["field"] == "all" or (field and s["field"] == field)]
    pool.sort(key=lambda s: {"National": 0, "State": 1, "Private": 2, "International": 3}.get(s.get("category", "National"), 0))
    top = pool[:4]
    lines = [f"Here are strong scholarships{' for ' + field if field else ''} you can apply to:"]
    for s in top:
        lines.append(f"- {s['name']} ({s.get('category', 'National')}) - {s['amount']}\n  Eligibility: {s['eligibility']}\n  Apply: {s['link']}")
    lines.append("\nRule of thumb: apply to at least 3 scholarships in your first month. Treat it like homework, not hope.")
    return "\n".join(lines)


def _reply_colleges(message):
    data = _load()
    field = _detect_field(message)
    colleges = [c for c in data["colleges"] if c["location"].endswith("India") and (not field or field in c["fields"])]
    colleges.sort(key=lambda c: c["annual_fee"])
    top = colleges[:5]
    lines = [f"Great value colleges{' for ' + field if field else ''} (by annual fee):"]
    for c in top:
        lines.append(f"- {c['name']} ({c['location'].split(',')[0]}) - {c['type']}, approx {c['annual_fee']:,} INR/yr, rating {c['rating']}/10")
    lines.append("\nAlways cross-check current fees and cutoffs on the official college website.")
    return "\n".join(lines)


def _reply_roadmap(message):
    field = _detect_field(message)
    if field:
        return (
            f"Here is your {FIELD_LABELS.get(field, field)} roadmap:\n"
            f"1. Build the foundation - focus on core subjects for the next 6 months.\n"
            f"2. Start hands-on work - projects, internships, or coaching for your target exam.\n"
            f"3. Get certified - take one industry-recognized course every quarter.\n"
            f"4. Build proof - portfolio, mock tests, and 2-3 real projects.\n"
            f"5. Launch - placements, higher studies, or your own venture.\n\n"
            f"{PATH_SUMMARIES.get(field, '')}\n\n"
            f"Use the Assessment page to generate a full personalised roadmap with colleges and scholarships."
        )
    return (
        "Here is a universal career roadmap:\n"
        "1. Explore - try subjects and skills for 3 months, keep what excites you.\n"
        "2. Choose a field and its entrance exam (JEE, NEET, CUET, CLAT...).\n"
        "3. Prepare consistently - 2-3 focused hours daily beats 8 hours of chaos.\n"
        "4. Enter college, then stack internships + skills + portfolio.\n"
        "5. Launch your career, then keep learning forever.\n\n"
        "Tell me your dream field and I will tailor this roadmap for you."
    )


def _reply_salary(field):
    if not field:
        return "Salary depends hugely on field, city and skills. Tell me the career you are curious about and I'll give you realistic numbers."
    summary = PATH_SUMMARIES.get(field, "")
    return (
        f"{summary}\n\n"
        "Rule of thumb: early career (0-3 yrs) builds skills, mid career (3-8 yrs) builds network,\n"
        "and senior years (8+) convert that into leadership. Specialize to accelerate growth."
    )


FIELD_LABELS = {}


def mentor_reply(message):
    msg = (message or "").strip()
    if not msg:
        return "Hey, I'm EMMA. Ask me about careers, exams, scholarships, colleges, resumes, or how to study. I'm here for you."

    m = msg.lower()
    field = _detect_field(msg)

    if not FIELD_LABELS:
        data = _load()
        FIELD_LABELS.update({k: v["label"] for k, v in data["fields"].items()})

    if re.search(r"\b(hi|hii|hello|hey|namaste)\b", m, flags=re.IGNORECASE):
        return "Hello! I'm EMMA, your AI career mentor. Ask me anything - career paths, exams like JEE/NEET/CUET/UPSC, scholarships, colleges, study plans, resumes or motivation. What are you aiming for?"

    if "who are you" in m or "your name" in m or "what can you do" in m:
        return "I'm EMMA - your personal AI Career Roadmap agent. I guide students across India on careers, entrance exams, colleges, scholarships and study plans. Ask me anything about your future."

    exam = _find_exam(m)
    if exam:
        return _reply_exam(exam)

    if any(k in m for k in ["scholarship", "funding", "financial aid", "financial support", "fee waiv", "grant"]):
        return _reply_scholarships(msg)

    if any(k in m for k in ["college", "university", "institute", "admission", "cutoff", "campus", "course for"]):
        return _reply_colleges(msg)

    if any(k in m for k in ["roadmap", "how do i start", "how to start", "what should i do", "path", "plan for", "plan to"]):
        return _reply_roadmap(msg)

    if any(k in m for k in ["salary", "earning", "growth", "lpa", "package", "pay", "income"]):
        return _reply_salary(field)

    if any(k in m for k in ["resume", "cv ", " my cv"]):
        return ("Resume advice from EMMA:\n"
                "1. One page for every 1-3 years of experience.\n"
                "2. Lead with impact, not responsibilities - 'Built X, improved Y by Z%'.\n"
                "3. Tailor it to each role's keywords.\n"
                "4. Projects and internships beat fancy templates.\n"
                "5. Get it reviewed by a senior in your field before applying.")

    if any(k in m for k in ["interview", "gd", "group discussion"]):
        return ("Interview coaching - quick hits:\n"
                "1. Research the role and company before the call.\n"
                "2. Prepare 5 STAR stories (Situation, Task, Action, Result).\n"
                "3. Practice aloud - your brain will freeze if your mouth hasn't rehearsed.\n"
                "4. Ask 2 smart questions at the end. Confidence is contagious.")

    if any(k in m for k in ["abroad", "study in usa", "study in uk", "study in canada", "study in australia", "germany", "overseas", "foreign"]):
        return ("Study abroad essentials:\n"
                "1. Exams: IELTS/TOEFL for English, GRE/GMAT for grad, SAT for US undergrad.\n"
                "2. Funding: Chevening, DAAD, Fulbright, Rhodes, Commonwealth and Gates Cambridge cover most costs.\n"
                "3. Target 2-3 safe, 2-3 match, and 2-3 dream universities.\n"
                "4. Apply early - many universities waive fees and increase aid for early applicants.\n"
                "5. Build a story: grades + projects + why-this-university matter together.")

    if any(k in m for k in ["study", "how to prepare", "preparation", "revise", "syllabus", "mock"]):
        return ("Smart study system from EMMA:\n"
                "1. Plan backward from exam day - finish syllabus 60% into your timeline.\n"
                "2. Active recall: close the book and write what you remember.\n"
                "3. Spaced repetition for long-term memory (try Anki).\n"
                "4. One mock test weekly, reviewed like a scientist.\n"
                "5. Sleep 7+ hours - memory consolidates while you sleep. Consistency > intensity.")

    if any(k in m for k in ["budget", "afford", "fees", "cost", "expensive", "money"]):
        return ("Making education affordable:\n"
                "1. Government colleges (IITs, NITs, DU, BHU) cost a fraction of private ones.\n"
                "2. Apply to scholarships on the National Scholarship Portal immediately.\n"
                "3. Use free resources: NCERT, Khan Academy, NPTEL, CS50.\n"
                "4. Consider work-study and internships during college.\n"
                "5. For study abroad, target scholarships first - they can cover 100% of costs.")

    if any(k in m for k in ["skill", "learn", "course", "certif", "what to learn"]):
        return ("Skill roadmap advice:\n"
                "1. Pick one skill at a time - depth beats breadth.\n"
                "2. Free resources first: CS50, freeCodeCamp, Khan Academy, NPTEL.\n"
                "3. Build one real project per skill - it cements learning.\n"
                "4. Get 1 industry certification per quarter.\n"
                "5. Share your progress publicly - it builds your network and confidence.")

    if any(k in m for k in ["motivat", "demotivat", "give up", "tired", "hopeless", "scared", "afraid", "stress", "overwhelm"]):
        return ("Hey, listen. Every legend was once a beginner who refused to quit.\n"
                "Dr. Kalam failed a job interview and still became the 11th President.\n"
                "Ritesh Agarwal was rejected dozens of times before OYO.\n\n"
                "Take one small step today - one chapter, one mock test, one application.\n"
                "Progress, not perfection. You are exactly where you need to be to build something great. Keep going. I believe in you.")

    if any(k in m for k in ["thank", "thanks", "awesome", "great", "cool", "nice"]):
        return "You're welcome! Come back anytime. Your future is a story worth writing - let's make it legendary. Ask me about exams, scholarships, colleges or study plans anytime."

    if field:
        return (
            f"{FIELD_LABELS.get(field)} is a fantastic choice. Here's the EMMA take:\n"
            f"{PATH_SUMMARIES.get(field, 'Focus on building real skills, projects and internships.')}\n\n"
            f"Top careers: {', '.join(FIELD_CAREERS.get(field, [])[:3])}.\n\n"
            f"Want the full roadmap? Use the Assessment page, or ask me about the exams, scholarships, or colleges for {FIELD_LABELS.get(field)}."
        )

    return (
        "I love that you're thinking about your future. To give you the sharpest advice, tell me one of these:\n"
        "- A career or field you're curious about (AI, engineering, medicine, UPSC...)\n"
        "- An exam (JEE, NEET, CUET, CLAT, UPSC, CAT...)\n"
        "- Scholarships, colleges, study plans, resume or interview prep\n\n"
        "I'm here to make your roadmap clear, practical and motivating."
    )


from engine.career_engine import FIELD_CAREERS  # noqa: E402  (kept at bottom to avoid import cost on every call)

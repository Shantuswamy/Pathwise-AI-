import json
import os
from difflib import SequenceMatcher

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "career_data.json")

EDU_LEVELS = {
    "high_school": "High School (Class 8-10)",
    "intermediate": "Intermediate (Class 11-12)",
    "bachelor": "Bachelor's / Undergraduate",
    "master": "Master's / Postgraduate",
}


def _load_data():
    return json.load(open(DATA_PATH, encoding="utf-8"))


_FIELDS = _load_data()["fields"]

FIELD_SKILLS = {k: v["skills"] for k, v in _FIELDS.items()}
FIELD_RESOURCES = {k: v["resources"] for k, v in _FIELDS.items()}
FIELD_CAREERS = {k: v["careers"] for k, v in _FIELDS.items()}
FIELD_DEGREES = {k: v["degrees"] for k, v in _FIELDS.items()}
FIELD_EXAMS = {k: v["exams"] for k, v in _FIELDS.items()}

GOAL_MAP = {
    "medical": [
        "doctor", "physician", "surgeon", "mbbs", "dentist", "nurse", "nursing", "pharmacist",
        "pharmacy", "physiotherapist", "veterinarian", "veterinary", "medical", "medicine",
        "healthcare", "public health", "clinical", "paramedic", "hospital", "radiologist",
        "cardiologist", "oncologist", "gynecologist", "pediatrician", "clinic",
    ],
    "law": [
        "lawyer", "attorney", "advocate", "judge", "judiciary", "legal", "law", "clat", "ailet",
        "prosecutor", "litigation", "legal advisor", "corporate lawyer", "civil judge", "nlu",
    ],
    "government": [
        "ias", "ips", "ifs", "civil services", "civil service", "upsc", "bureaucrat",
        "police officer", "police", "collector", "government officer", "administrative officer",
        "defence", "army officer", "air force officer", "navy officer", "nda", "cds", "ssc cgl",
        "state psc", "diplomat", "government job", "government service", "ips officer", "government",
    ],
    "finance": [
        "chartered accountant", "ca", "accountant", "accounting", "finance", "investment banker",
        "investment banking", "cfa", "financial analyst", "auditor", "tax", "wealth manager",
        "banker", "stock", "actuary", "cma", "audit",
    ],
    "design": [
        "fashion designer", "fashion", "graphic designer", "ui ux designer", "ux designer",
        "ui designer", "product designer", "interior designer", "nift", "creative designer",
        "visual designer", "logo designer", "illustrator",
    ],
    "animation": [
        "animator", "animation", "vfx", "vfx artist", "game designer", "gaming", "motion designer",
        "3d artist", "character artist", "movie animation", "cg artist", "game developer",
    ],
    "engineering": [
        "engineer", "engineering", "civil engineer", "mechanical engineer", "electrical engineer",
        "electronics engineer", "aerospace engineer", "robotics engineer", "automobile engineer",
        "structural engineer", "b.tech", "btech", "engineering",
    ],
    "software": [
        "software developer", "software engineer", "developer", "programmer", "programming",
        "web developer", "app developer", "full stack", "android developer", "backend developer",
        "frontend developer", "computer science", "software", "coding",
    ],
    "ai": [
        "ai engineer", "artificial intelligence", "machine learning", "ml engineer", "data scientist",
        "data science", "data analyst", "deep learning", "ai researcher", "ml",
    ],
    "cybersecurity": [
        "cybersecurity", "cyber security", "ethical hacker", "security engineer", "hacker",
        "security analyst", "penetration tester", "hacking", "information security",
    ],
    "cloud": [
        "cloud architect", "cloud engineer", "devops engineer", "devops", "cloud computing",
        "site reliability engineer", "aws", "azure", "cloud",
    ],
    "science": [
        "scientist", "researcher", "research scientist", "physicist", "chemist", "biologist",
        "biotechnologist", "astronomer", "space scientist", "science", "isro scientist",
        "drdo scientist", "mathematician", "physicist",
    ],
    "arts": [
        "psychologist", "psychology", "clinical psychology", "journalist", "journalism", "writer",
        "author", "poet", "content writer", "sociologist", "historian", "philosopher",
        "anthropologist", "social worker", "archaeologist", "economist",
    ],
    "aviation": [
        "pilot", "commercial pilot", "airline pilot", "aviation", "flying", "airline", "dgca",
        "aircraft pilot", "helicopter pilot", "cpl", "air force",
    ],
    "education": [
        "teacher", "school teacher", "teaching", "professor", "lecturer", "education", "tutor",
        "special educator", "principal", "educator", "b.ed", "ctet", "tet", "faculty",
    ],
    "business": [
        "business", "entrepreneur", "startup", "business owner", "management", "manager",
        "marketing", "sales", "hr", "consultant", "ceo", "mba", "company", "businessman",
        "businesswoman",
    ],
}

GOAL_PRIORITY = [
    "medical", "law", "government", "finance", "aviation", "education",
    "design", "animation", "engineering", "software", "ai", "cybersecurity",
    "cloud", "science", "arts", "business",
]


def _similarity_score(text, keyword):
    return SequenceMatcher(None, text.lower(), keyword.lower()).ratio()


def _match_goal(text):
    if not text:
        return None
    t = text.lower()
    best_field, best_score = None, 0
    for field, phrases in GOAL_MAP.items():
        score = sum(len(p) for p in phrases if p in t)
        if score > best_score:
            best_field, best_score = field, score
        elif score == best_score and score > 0:
            best_field = min(best_field, field, key=lambda f: GOAL_PRIORITY.index(f))
    return best_field if best_score > 0 else None


def _match_interest_keywords(text, fields):
    if not text:
        return None
    t = text.lower()
    best, best_score = None, 0.0
    for key, meta in fields.items():
        score = 0.0
        for kw in meta["keywords"]:
            if kw in t:
                score += 1.0
            score = max(score, _similarity_score(t, kw))
        if score > best_score:
            best_score = score
            best = key
    return best if best_score > 0.3 else None


def _detect_field_source(interests, goal, selected_field):
    data = json.load(open(DATA_PATH, encoding="utf-8"))
    fields = data["fields"]
    selected_field = (selected_field or "").strip().lower()

    goal_field = _match_goal(goal)
    if goal_field:
        return goal_field, "goal"

    if selected_field in fields:
        return selected_field, "selected"

    interest_field = _match_goal(interests)
    if interest_field:
        return interest_field, "interests"

    interest_keyword_field = _match_interest_keywords(interests, fields)
    if interest_keyword_field:
        return interest_keyword_field, "interests"

    return None, "unclear"


def detect_field(interests, goal, selected_field):
    field, _ = _detect_field_source(interests, goal, selected_field)
    return field


def _study_intensity(hours_per_day):
    hours = float(hours_per_day or 2)
    if hours >= 5:
        return "high", "5+ hours/day - aggressive pace"
    if hours >= 3:
        return "medium", "3-4 hours/day - balanced pace"
    return "low", "1-2 hours/day - steady pace"


def _budget_tier(annual_budget):
    budget = float(annual_budget or 200000)
    if budget >= 2500000:
        return "high", "Premium budget - private colleges and study-abroad are feasible."
    if budget >= 1000000:
        return "mid_high", "Comfortable budget - mix of top public and private options."
    if budget >= 300000:
        return "mid", "Moderate budget - public colleges + scholarships recommended."
    return "low", "Low budget - government colleges and scholarship-focused planning advised."


def _budget_plan(annual_budget):
    budget = float(annual_budget or 200000)
    tuition_pct = 0.5 if budget >= 300000 else 0.35
    tuition = budget * tuition_pct
    living = budget * 0.30
    supplies = budget * 0.10
    exam_coaching = budget * 0.10
    emergency = budget * 0.05
    return {
        "tuition": round(tuition),
        "living": round(living),
        "supplies": round(supplies),
        "exam_coaching": round(exam_coaching),
        "emergency": round(emergency),
    }


def _build_roadmap(field, edu_level, goal, hours_per_day):
    intensity, intensity_msg = _study_intensity(hours_per_day)
    phases = []

    if edu_level == "high_school":
        phases = [
            {"phase": "Complete Class 10 with strong basics", "duration": "1 year", "tasks": [
                "Score 85%+ in core subjects (Math, Science, English)",
                "Explore interests through books and online videos",
                "Start a habit of 1 hour daily self-study",
            ], "milestone": "Strong foundation + clarity of interest"},
            {"phase": "Choose the right stream (Class 11-12)", "duration": "2 years", "tasks": [
                "Pick Science (PCM/PCB) or Commerce based on " + FIELD_CAREERS[field][0],
                "Join coaching or use free online resources for entrance prep",
                f"Target: {FIELD_EXAMS[field][0]}",
            ], "milestone": "Stream selected and entrance prep started"},
            {"phase": "Clear entrance exams", "duration": "1 year", "tasks": [
                "Prepare for: " + ", ".join(FIELD_EXAMS[field][:2]),
                "Solve 2 mock tests every week",
                "Revise NCERT thoroughly",
            ], "milestone": "Admission into a good college"},
            {"phase": "Undergraduate degree in " + FIELD_DEGREES[field], "duration": "3-4 years", "tasks": [
                "Maintain 8+ CGPA",
                "Join college clubs related to " + FIELD_CAREERS[field][0],
                "Complete at least 2 internships",
            ], "milestone": "Degree + 2 internships"},
            {"phase": "Build portfolio + job readiness", "duration": "1-2 years", "tasks": [
                "Take advanced skill courses (see resources below)",
                "Build 2-3 real projects",
                "Prepare resume and practice interviews",
            ], "milestone": "Job offer / higher studies admission"},
        ]
    elif edu_level == "intermediate":
        phases = [
            {"phase": "Complete Class 12 (board exams)", "duration": "1 year", "tasks": [
                "Score 85%+ for top college eligibility",
                "Shortlist target colleges and their cutoffs",
            ], "milestone": "Board exam done, college list ready"},
            {"phase": "Crack entrance exams", "duration": "1 year", "tasks": [
                "Prepare for: " + ", ".join(FIELD_EXAMS[field][:2]),
                "Appear for CUET / CLAT / NEET / JEE as applicable",
                "Give 2 mocks weekly, analyze mistakes",
            ], "milestone": "College admission secured"},
            {"phase": "Undergraduate degree in " + FIELD_DEGREES[field], "duration": "3-4 years", "tasks": [
                "8+ CGPA target",
                "2 internships / live projects",
                "Join professional societies",
            ], "milestone": "Degree + experience"},
            {"phase": "Career launch", "duration": "1 year", "tasks": [
                "Specialize in " + FIELD_CAREERS[field][0],
                "Campus placement prep / higher studies (GRE, CAT, etc.)",
            ], "milestone": "Placed or admitted to higher studies"},
        ]
    elif edu_level == "bachelor":
        phases = [
            {"phase": "Strengthen core subjects", "duration": "6 months - 1 year", "tasks": [
                "Fix weak subjects immediately",
                "Target 8.5+ CGPA this year",
            ], "milestone": "Strong academic standing"},
            {"phase": "Internships + skill building", "duration": "1 year", "tasks": [
                "Apply to 10+ internships in " + FIELD_CAREERS[field][0],
                "Learn advanced tools of the field",
                "Take certifications from the resources below",
            ], "milestone": "2 internships completed"},
            {"phase": "Specialization or placement", "duration": "1 year", "tasks": [
                "Decide: job vs higher studies (CAT/GRE/GATE)",
                "Build final portfolio/projects",
                "Practice aptitude + interviews",
            ], "milestone": "Placement or higher-study admission"},
        ]
    else:
        phases = [
            {"phase": "Complete master's with distinction", "duration": "1-2 years", "tasks": [
                "Pick specialization aligned to " + FIELD_CAREERS[field][0],
                "Publish research / complete capstone project",
            ], "milestone": "Master's completed"},
            {"phase": "Industry entry / research", "duration": "1 year", "tasks": [
                "Apply to 20+ jobs / PhD programs",
                "Network on LinkedIn",
                "Attend 3+ industry conferences or webinars",
            ], "milestone": "Job offer or PhD admission"},
            {"phase": "Early career growth", "duration": "2 years", "tasks": [
                "Get promoted / switch to better role",
                "Mentor juniors, build reputation",
            ], "milestone": "Established in career"},
        ]

    return phases, intensity, intensity_msg


def _skills_analysis(field, selected_skills):
    required = FIELD_SKILLS[field]
    selected = set(s.lower() for s in (selected_skills or []))
    matched = [s for s in required if s in selected]
    match_pct = round(len(matched) / len(required) * 100)
    missing = [s for s in required if s not in matched]
    return match_pct, missing, matched


def _affordable_colleges(data, field, annual_budget):
    budget = float(annual_budget or 200000)
    affordable = []
    for c in data["colleges"]:
        if field in c["fields"]:
            affordable.append(c)
    affordable.sort(key=lambda c: (0 if c["annual_fee"] <= budget * 0.5 else 1, c["annual_fee"]))
    return affordable


def _validate_goal_alignment(goal, field, source):
    aligned = field is not None
    goal_text = (goal or "").strip()
    return {
        "goal_detected": goal_text or "No goal provided",
        "category_detected": field or "Unclear - needs clarification",
        "detection_source": source,
        "roadmap_matches_goal": aligned,
        "colleges_match_goal": aligned,
        "scholarships_match_goal": aligned,
        "exams_match_goal": aligned,
        "courses_match_goal": aligned,
        "all_ok": aligned,
    }


def _unclear_report(profile, validation):
    annual_budget = float(profile.get("annual_budget") or 200000)
    hours = float(profile.get("hours_per_day") or 2)
    return {
        "field": "unclear",
        "field_label": "Career goal not recognized",
        "goal_validation": validation,
        "phases": [{
            "phase": "Let's pin down your exact goal",
            "duration": "Immediate",
            "tasks": [
                "Tell us a specific career goal - e.g. Doctor, Engineer, Lawyer, Pilot, IAS Officer, CA, Teacher, Fashion Designer, Psychologist.",
                "If you already know the area, pick it from the field dropdown.",
                "Resubmit and the roadmap, colleges, exams and scholarships will match that goal exactly.",
            ],
            "milestone": "A clear, specific career goal",
        }],
        "careers": [],
        "colleges": [],
        "scholarships": [],
        "resources": {"basics": [], "intermediate": [], "advanced": []},
        "tips": ["State a specific career goal so every recommendation stays aligned with it."],
        "suggestions": ["We could not detect a clear career goal from your answers. Please tell us a specific one."],
        "match_pct": 0,
        "intensity": "low",
        "intensity_msg": "",
        "tier": "low",
        "tier_msg": "",
        "budget_plan": _budget_plan(annual_budget),
        "annual_budget": int(annual_budget),
        "hours_per_day": int(hours),
    }


def generate_report(profile):
    data = _load_data()
    field, source = _detect_field_source(
        profile.get("interests"), profile.get("goal"), profile.get("field")
    )
    validation = _validate_goal_alignment(profile.get("goal"), field, source)
    if field is None:
        return _unclear_report(profile, validation)

    edu_level = profile.get("edu_level", "high_school")
    annual_budget = float(profile.get("annual_budget") or 200000)
    hours = float(profile.get("hours_per_day") or 2)

    phases, intensity, intensity_msg = _build_roadmap(field, edu_level, profile.get("goal"), hours)
    tier, tier_msg = _budget_tier(annual_budget)
    budget_plan = _budget_plan(annual_budget)
    match_pct, missing, matched = _skills_analysis(field, profile.get("skills"))
    colleges = _affordable_colleges(data, field, annual_budget)
    scholarships = [s for s in data["scholarships"] if s["field"] == "all" or s["field"] == field]

    resources = FIELD_RESOURCES[field]
    careers = FIELD_CAREERS[field]

    tips = _build_tips(tier, field, intensity, match_pct, annual_budget, hours)

    suggestions = []
    if not profile.get("skills"):
        suggestions.append("You did not select any skills. Add what you already know to get a sharper skill gap analysis.")
    if hours < 2:
        suggestions.append("You study less than 2 hours a day. The roadmap is paced for a steady, low-intensity plan - consider increasing to 3+ hours to move faster.")
    if match_pct < 40:
        suggestions.append("Most of the core skills for this field are missing. Prioritize them in the first phase of the roadmap.")
    if source == "interests":
        suggestions.append("Your career goal was not stated, so the report is based on your interests. Add a specific goal (e.g. 'Doctor', 'Pilot') for an exact match.")

    return {
        "field": field,
        "field_label": data["fields"][field]["label"],
        "goal_validation": validation,
        "intensity": intensity,
        "intensity_msg": intensity_msg,
        "tier": tier,
        "tier_msg": tier_msg,
        "budget_plan": budget_plan,
        "match_pct": match_pct,
        "missing_skills": missing,
        "matched_skills": matched,
        "phases": phases,
        "resources": resources,
        "colleges": colleges[:6],
        "scholarships": scholarships,
        "careers": careers,
        "suggestions": suggestions,
        "tips": tips,
        "annual_budget": int(annual_budget),
        "hours_per_day": int(hours),
    }


def _build_tips(tier, field, intensity, match_pct, annual_budget, hours):
    tips = []
    tips.append("Apply to 3-5 scholarships listed below in the first month - treat it like homework.")
    if tier == "low":
        tips.append("Prefer government/state colleges where fees are under 1L/year. Cut coaching cost by using free online content (Khan Academy, NPTEL, free online courses).")
        tips.append("Use library resources and second-hand books to save up to 40% on study material.")
        tips.append("Look for work-study and on-campus jobs during college.")
    elif tier == "mid":
        tips.append("Mix 1 top public college with 1 private backup. Keep living costs under 30% of budget.")
        tips.append("Start a small freelance/gig income in your field to make the budget self-sustaining.")
    elif tier == "mid_high":
        tips.append("You can afford good private colleges. Still apply for merit scholarships - they cover up to 100% of tuition.")
        tips.append("Consider 1-2 semesters of study-abroad exchange to boost your profile.")
    else:
        tips.append("Premium options are feasible. Research study-abroad funding (Chevening, DAAD) that covers most costs.")
        tips.append("International unis often waive application fees - apply early to maximize aid.")

    if intensity == "low":
        tips.append("With " + str(int(hours)) + "h/day, avoid overloading. One certification per 3 months is realistic.")
    elif intensity == "medium":
        tips.append("With " + str(int(hours)) + "h/day you can complete 1 certification every 1.5 months.")
    else:
        tips.append("With " + str(int(hours)) + "h/day you can fast-track - compress the roadmap by 6-12 months.")

    if match_pct >= 70:
        tips.append("Your skill match is strong - focus on projects and internships instead of more courses.")
    elif match_pct >= 40:
        tips.append("Half of the core skills are missing - balance learning with practice projects.")
    else:
        tips.append("Build the missing core skills first; most of them are free to learn online.")

    return tips

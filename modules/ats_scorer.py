"""
ats_scorer.py
-------------
All scoring intelligence for ResumeXtract AI Pro:
 - ATS compatibility score
 - Resume strength meter (weighted section breakdown)
 - Job role match score + missing skill detection
 - Keyword frequency analysis
 - Rule-based improvement suggestions
 - Candidate summary generator

All scores are heuristic (rule-based), transparent, and explainable —
appropriate for an academic / internship-grade ATS simulation.
"""

import re
from collections import Counter

from modules.skill_data import JOB_ROLES, ACTION_VERBS, STOPWORDS, SKILL_TO_CATEGORY


# --------------------------------------------------------------------------
# ATS SCORE
# --------------------------------------------------------------------------

def calculate_ats_score(parsed: dict) -> dict:
    """
    Returns a dict with a 0-100 ATS score and a breakdown of each
    scoring component, so the UI can render a transparent explanation.
    """
    text = parsed.get("raw_text", "") or ""
    text_low = text.lower()
    breakdown = {}

    # 1. Contact information completeness (20 pts)
    contact_score = 0
    if parsed.get("email") != "Not found":
        contact_score += 8
    if parsed.get("phone") != "Not found":
        contact_score += 7
    if parsed.get("linkedin") != "Not found" or parsed.get("github") != "Not found":
        contact_score += 5
    breakdown["Contact Information"] = contact_score

    # 2. Core sections present (25 pts)
    section_score = 0
    for key, pts in [("education", 6), ("experience", 8), ("projects", 6), ("certifications", 5)]:
        if parsed.get(key) and parsed.get(key) != "Not found":
            section_score += pts
    breakdown["Section Completeness"] = section_score

    # 3. Skills richness (20 pts)
    skill_count = len(parsed.get("skills", []))
    skill_score = min(20, skill_count * 2)
    breakdown["Skills Coverage"] = skill_score

    # 4. Action verbs / achievement language (15 pts)
    verb_hits = sum(1 for v in ACTION_VERBS if re.search(r"\b" + v + r"\b", text_low))
    verb_score = min(15, verb_hits * 2)
    breakdown["Action-Oriented Language"] = verb_score

    # 5. Quantifiable achievements — presence of numbers/percentages (10 pts)
    numbers = re.findall(r"\b\d+%|\b\d+\+|\b\d{2,}\b", text)
    quant_score = min(10, len(numbers))
    breakdown["Quantifiable Impact"] = quant_score

    # 6. Resume length / word count sanity (10 pts)
    wc = parsed.get("word_count", 0)
    if 250 <= wc <= 900:
        length_score = 10
    elif 150 <= wc < 250 or 900 < wc <= 1200:
        length_score = 6
    else:
        length_score = 2
    breakdown["Length Optimization"] = length_score

    total = sum(breakdown.values())
    total = max(0, min(100, total))

    if total >= 85:
        verdict = "Excellent — Highly ATS-friendly"
    elif total >= 70:
        verdict = "Good — Minor improvements recommended"
    elif total >= 50:
        verdict = "Fair — Several gaps to address"
    else:
        verdict = "Needs Work — Major ATS risks present"

    return {"score": total, "breakdown": breakdown, "verdict": verdict}


# --------------------------------------------------------------------------
# RESUME STRENGTH METER
# --------------------------------------------------------------------------

def calculate_resume_strength(parsed: dict) -> dict:
    """
    A distinct, complementary metric to the ATS score — evaluates overall
    resume 'quality' from a human-reviewer lens using weighted categories.
    """
    weights = {
        "Contact Info": 10,
        "Skills": 20,
        "Experience": 25,
        "Projects": 20,
        "Education": 15,
        "Certifications": 10,
    }
    scores = {}

    scores["Contact Info"] = weights["Contact Info"] if (
        parsed.get("email") != "Not found" and parsed.get("phone") != "Not found"
    ) else weights["Contact Info"] * 0.4

    skill_count = len(parsed.get("skills", []))
    scores["Skills"] = min(weights["Skills"], skill_count * 1.8)

    scores["Experience"] = weights["Experience"] if parsed.get("experience") not in (None, "Not found") else 0
    scores["Projects"] = weights["Projects"] if parsed.get("projects") not in (None, "Not found") else 0
    scores["Education"] = weights["Education"] if parsed.get("education") not in (None, "Not found") else 0
    scores["Certifications"] = weights["Certifications"] if parsed.get("certifications") not in (None, "Not found") else 0

    total = round(sum(scores.values()))
    total = max(0, min(100, total))

    if total >= 80:
        label = "Strong"
    elif total >= 55:
        label = "Moderate"
    else:
        label = "Weak"

    return {"total": total, "label": label, "breakdown": {k: round(v) for k, v in scores.items()}}


# --------------------------------------------------------------------------
# JOB ROLE MATCH + MISSING SKILLS
# --------------------------------------------------------------------------

def job_match_score(parsed_skills: list, job_role: str) -> dict:
    required = set(JOB_ROLES.get(job_role, []))
    candidate = set(s.lower() for s in parsed_skills)

    matched = sorted(required & candidate)
    missing = sorted(required - candidate)
    extra = sorted(candidate - required)

    match_pct = round((len(matched) / len(required)) * 100) if required else 0

    return {
        "job_role": job_role,
        "match_percent": match_pct,
        "matched_skills": matched,
        "missing_skills": missing,
        "extra_skills": extra,
        "required_total": len(required),
    }


def skill_category_breakdown(skills: list) -> dict:
    """Groups extracted skills by category for visualization."""
    counts = Counter()
    for s in skills:
        category = SKILL_TO_CATEGORY.get(s.lower(), "Other")
        counts[category] += 1
    return dict(counts)


# --------------------------------------------------------------------------
# KEYWORD FREQUENCY
# --------------------------------------------------------------------------

def keyword_frequency(text: str, top_n: int = 15) -> list:
    words = re.findall(r"[A-Za-z][A-Za-z+.#]{2,}", text.lower())
    filtered = [w for w in words if w not in STOPWORDS and len(w) > 2]
    counts = Counter(filtered)
    return counts.most_common(top_n)


# --------------------------------------------------------------------------
# IMPROVEMENT SUGGESTIONS
# --------------------------------------------------------------------------

def generate_suggestions(parsed: dict, ats_result: dict) -> list:
    suggestions = []
    text_low = (parsed.get("raw_text") or "").lower()

    if parsed.get("email") == "Not found":
        suggestions.append(("Contact", "Add a professional email address near the top of your resume."))
    if parsed.get("phone") == "Not found":
        suggestions.append(("Contact", "Add a reachable phone number so recruiters can contact you directly."))
    if parsed.get("linkedin") == "Not found":
        suggestions.append(("Branding", "Add your LinkedIn profile URL to strengthen your professional presence."))
    if parsed.get("github") == "Not found":
        suggestions.append(("Branding", "Add your GitHub profile URL — especially valuable for technical roles."))

    if len(parsed.get("skills", [])) < 6:
        suggestions.append(("Skills", "List more relevant technical skills (aim for 8-15) to improve keyword matching."))

    if parsed.get("projects") in (None, "Not found"):
        suggestions.append(("Projects", "Add a Projects section — recruiters and ATS systems weigh hands-on work heavily."))

    if parsed.get("certifications") in (None, "Not found"):
        suggestions.append(("Certifications", "Consider adding relevant certifications to validate your skills."))

    verb_hits = sum(1 for v in ACTION_VERBS if re.search(r"\b" + v + r"\b", text_low))
    if verb_hits < 4:
        suggestions.append(("Language", "Use more strong action verbs (e.g. 'developed', 'led', 'optimized') to describe achievements."))

    numbers = re.findall(r"\b\d+%|\b\d+\+|\b\d{2,}\b", parsed.get("raw_text", "") or "")
    if len(numbers) < 3:
        suggestions.append(("Impact", "Quantify achievements with numbers (e.g. 'improved performance by 30%')."))

    wc = parsed.get("word_count", 0)
    if wc < 200:
        suggestions.append(("Length", "Your resume looks too short. Expand on your experience, projects, and skills."))
    elif wc > 1000:
        suggestions.append(("Length", "Your resume is quite long. Trim it to focus on the most relevant, recent content."))

    if not suggestions:
        suggestions.append(("Great Job", "Your resume covers all core sections well. Fine-tune wording for the specific role you're targeting."))

    return suggestions


# --------------------------------------------------------------------------
# CANDIDATE SUMMARY GENERATOR
# --------------------------------------------------------------------------

def generate_candidate_summary(parsed: dict, ats_result: dict, strength_result: dict) -> str:
    name = parsed.get("name", "The candidate")
    skills = parsed.get("skills", [])
    top_skills = ", ".join(skills[:6]) if skills else "no clearly listed technical skills"
    ats_score = ats_result.get("score", 0)
    strength_label = strength_result.get("label", "Moderate")

    has_projects = parsed.get("projects") not in (None, "Not found")
    has_exp = parsed.get("experience") not in (None, "Not found")

    summary = (
        f"{name} presents a resume with an ATS compatibility score of {ats_score}/100 "
        f"and an overall resume strength rated as **{strength_label}**. "
        f"The candidate's profile highlights proficiency in {top_skills}. "
    )

    if has_exp and has_projects:
        summary += "The resume demonstrates both practical work experience and hands-on project involvement, "
        summary += "indicating readiness for applied technical roles. "
    elif has_projects:
        summary += "While formal work experience is limited, the candidate showcases relevant project work "
        summary += "that reflects applied technical ability — typical of an internship-ready profile. "
    elif has_exp:
        summary += "The candidate brings direct work experience, though project documentation could be expanded further. "
    else:
        summary += "The resume would benefit from adding project or experience details to strengthen the overall profile. "

    if parsed.get("linkedin") != "Not found" or parsed.get("github") != "Not found":
        summary += "Professional/portfolio links are present, supporting further verification of the candidate's work."
    else:
        summary += "Adding LinkedIn/GitHub links would further strengthen the candidate's professional footprint."

    return summary

"""
parser.py
---------
Handles all resume ingestion logic:
 - PDF text extraction (pdfplumber primary, PyPDF2 fallback)
 - Regex-based field extraction (name, email, phone, links)
 - Section-aware extraction (skills, education, experience, projects, certifications)

Every function is defensive: resumes are unstructured text and extraction
must never crash the app, only degrade gracefully to "Not found".
"""

import re
import io

import pdfplumber
from PyPDF2 import PdfReader

from modules.skill_data import ALL_SKILLS, SKILL_TO_CATEGORY

# --------------------------------------------------------------------------
# PDF TEXT EXTRACTION
# --------------------------------------------------------------------------

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extract raw text from a PDF's bytes.
    Tries pdfplumber first (better layout handling); falls back to PyPDF2
    if pdfplumber fails or returns empty text (e.g. some malformed PDFs).
    """
    text = ""

    # --- Attempt 1: pdfplumber -------------------------------------------------
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            pages_text = [page.extract_text() or "" for page in pdf.pages]
            text = "\n".join(pages_text).strip()
    except Exception:
        text = ""

    # --- Attempt 2: PyPDF2 fallback --------------------------------------------
    if not text:
        try:
            reader = PdfReader(io.BytesIO(file_bytes))
            pages_text = [page.extract_text() or "" for page in reader.pages]
            text = "\n".join(pages_text).strip()
        except Exception:
            text = ""

    return text


# --------------------------------------------------------------------------
# CONTACT INFO EXTRACTION
# --------------------------------------------------------------------------

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_RE = re.compile(
    r"(\+\d{1,3}[\s.-]?)?(\(?\d{2,5}\)?[\s.-]?){2,4}\d{2,5}"
)
LINKEDIN_RE = re.compile(r"(https?://)?(www\.)?linkedin\.com/[A-Za-z0-9\-_/]+", re.I)
GITHUB_RE = re.compile(r"(https?://)?(www\.)?github\.com/[A-Za-z0-9\-_/]+", re.I)


def extract_email(text: str) -> str:
    match = EMAIL_RE.search(text)
    return match.group(0) if match else "Not found"


def extract_phone(text: str) -> str:
    # Search on full text, filter to plausible phone-length digit strings
    for match in PHONE_RE.finditer(text):
        raw = match.group(0)
        digits = re.sub(r"\D", "", raw)
        if 9 <= len(digits) <= 13:
            return raw.strip()
    return "Not found"


def extract_links(text: str) -> dict:
    linkedin = LINKEDIN_RE.search(text)
    github = GITHUB_RE.search(text)
    return {
        "linkedin": ("https://" + linkedin.group(0).lstrip("https://").lstrip("http://")
                     if linkedin else "Not found"),
        "github": ("https://" + github.group(0).lstrip("https://").lstrip("http://")
                   if github else "Not found"),
    }


def extract_name(text: str) -> str:
    """
    Heuristic: the candidate's name is almost always the first non-empty
    line of the resume that doesn't look like an email, phone number,
    section header, or URL.
    """
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    header_words = {
        "resume", "curriculum vitae", "cv", "profile", "summary", "objective",
        "contact", "email", "phone", "address"
    }
    for line in lines[:8]:
        low = line.lower()
        if EMAIL_RE.search(line) or GITHUB_RE.search(line) or LINKEDIN_RE.search(line):
            continue
        if any(h in low for h in header_words):
            continue
        if re.search(r"\d{4,}", line):
            continue
        words = line.split()
        if 1 <= len(words) <= 5 and len(line) < 60:
            # Looks like "Firstname Lastname" style line
            return line.title() if line.isupper() else line
    return "Not found"


# --------------------------------------------------------------------------
# SECTION DETECTION
# --------------------------------------------------------------------------

SECTION_HEADERS = {
    "education": ["education", "academic background", "academic qualification", "qualifications"],
    "experience": ["experience", "work experience", "professional experience", "employment history", "internship"],
    "projects": ["projects", "academic projects", "personal projects", "key projects"],
    "certifications": ["certifications", "certificates", "licenses & certifications", "courses"],
    "skills": ["skills", "technical skills", "core competencies", "key skills", "skill set"],
}


def _split_into_sections(text: str) -> dict:
    """
    Splits resume text into sections based on common header keywords.
    Returns a dict of section_name -> section_text.
    """
    lines = text.split("\n")
    section_map = {}
    current_section = "header"
    buffer = []

    def flag_section(line_low):
        for sec, keywords in SECTION_HEADERS.items():
            for kw in keywords:
                # Treat as a header only if the line is short (a title, not a sentence)
                if kw in line_low and len(line_low) < 40:
                    return sec
        return None

    for line in lines:
        line_low = line.strip().lower()
        matched = flag_section(line_low)
        if matched:
            section_map[current_section] = "\n".join(buffer)
            current_section = matched
            buffer = []
        else:
            buffer.append(line)
    section_map[current_section] = "\n".join(buffer)
    return section_map


def extract_skills(text: str) -> list:
    """Match known skills (from the master skill DB) against resume text."""
    text_low = text.lower()
    found = []
    for skill in ALL_SKILLS:
        pattern = r"(?<![a-zA-Z0-9+#.])" + re.escape(skill) + r"(?![a-zA-Z0-9+#])"
        if re.search(pattern, text_low):
            found.append(skill)
    # De-duplicate while preserving nice display case
    display = sorted(set(found))
    return display


def extract_section_text(text: str, section_name: str, max_chars: int = 1200) -> str:
    sections = _split_into_sections(text)
    content = sections.get(section_name, "").strip()
    if not content:
        return "Not found"
    return content[:max_chars]


def extract_education(text: str) -> str:
    return extract_section_text(text, "education")


def extract_experience(text: str) -> str:
    return extract_section_text(text, "experience")


def extract_projects(text: str) -> str:
    return extract_section_text(text, "projects")


def extract_certifications(text: str) -> str:
    return extract_section_text(text, "certifications")


# --------------------------------------------------------------------------
# MASTER PARSE FUNCTION
# --------------------------------------------------------------------------

def parse_resume(filename: str, file_bytes: bytes) -> dict:
    """
    Runs the full extraction pipeline on a single resume and returns a
    structured dictionary — the single source of truth consumed by every
    other page/module in the app.
    """
    text = extract_text_from_pdf(file_bytes)

    if not text:
        return {
            "filename": filename,
            "raw_text": "",
            "name": "Not found",
            "email": "Not found",
            "phone": "Not found",
            "linkedin": "Not found",
            "github": "Not found",
            "skills": [],
            "education": "Not found",
            "experience": "Not found",
            "projects": "Not found",
            "certifications": "Not found",
            "word_count": 0,
            "error": "Could not extract text from this PDF. It may be a scanned image "
                     "without a text layer, or password-protected.",
        }

    links = extract_links(text)
    data = {
        "filename": filename,
        "raw_text": text,
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "linkedin": links["linkedin"],
        "github": links["github"],
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience": extract_experience(text),
        "projects": extract_projects(text),
        "certifications": extract_certifications(text),
        "word_count": len(text.split()),
        "error": None,
    }
    return data

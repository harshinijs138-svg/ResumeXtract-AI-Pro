"""
utils.py
--------
Small shared helpers: session-state initialization, CSV/JSON export
builders, and misc formatting utilities used across pages.
"""

import json
import io
import pandas as pd
import streamlit as st


def init_session_state():
    if "resumes" not in st.session_state:
        st.session_state.resumes = []          # list of parsed dicts (+ scores)
    if "active_resume_idx" not in st.session_state:
        st.session_state.active_resume_idx = 0
    if "selected_job_role" not in st.session_state:
        st.session_state.selected_job_role = "Data Scientist"


def resume_display_label(resume: dict, idx: int) -> str:
    name = resume.get("name", "Unknown")
    if name in (None, "Not found", ""):
        name = resume.get("filename", f"Candidate {idx+1}")
    return f"{idx+1}. {name}"


def flatten_resume_for_export(resume: dict) -> dict:
    """Flattens a parsed resume dict into an export-friendly flat record."""
    return {
        "File Name": resume.get("filename", ""),
        "Name": resume.get("name", ""),
        "Email": resume.get("email", ""),
        "Phone": resume.get("phone", ""),
        "LinkedIn": resume.get("linkedin", ""),
        "GitHub": resume.get("github", ""),
        "Skills": ", ".join(resume.get("skills", [])),
        "Skill Count": len(resume.get("skills", [])),
        "Education": (resume.get("education") or "").replace("\n", " ")[:300],
        "Experience": (resume.get("experience") or "").replace("\n", " ")[:300],
        "Projects": (resume.get("projects") or "").replace("\n", " ")[:300],
        "Certifications": (resume.get("certifications") or "").replace("\n", " ")[:300],
        "ATS Score": resume.get("ats_score", ""),
        "Resume Strength": resume.get("strength_score", ""),
        "Word Count": resume.get("word_count", ""),
    }


def resumes_to_dataframe(resumes: list) -> pd.DataFrame:
    rows = [flatten_resume_for_export(r) for r in resumes]
    return pd.DataFrame(rows)


def df_to_csv_bytes(df: pd.DataFrame) -> bytes:
    buffer = io.StringIO()
    df.to_csv(buffer, index=False)
    return buffer.getvalue().encode("utf-8")


def resumes_to_json_bytes(resumes: list) -> bytes:
    export_ready = []
    for r in resumes:
        item = dict(r)
        item.pop("raw_text", None)  # exclude raw dump text from JSON export
        export_ready.append(item)
    return json.dumps(export_ready, indent=2, default=str).encode("utf-8")


def truncate(text: str, length: int = 220) -> str:
    if not text:
        return ""
    return text if len(text) <= length else text[:length].rstrip() + "…"

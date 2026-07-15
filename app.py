"""
app.py
======
ResumeXtract AI Pro — AI-powered resume analysis, parsing, and ATS
intelligence platform.

Developer : Harshini J
Degree    : B.Tech CSE (Applied AI)
GitHub    : https://github.com/harshinijs138-svg

Run locally with:
    streamlit run app.py

This file only wires together the sidebar navigation and page modules.
All parsing, scoring, and UI logic lives inside the `modules/` package.
"""

import os
import streamlit as st

from modules.utils import init_session_state
from modules.pages import (
    home,
    resume_parser,
    ats_analyzer,
    skill_analyzer,
    candidate_dashboard,
    resume_suggestions,
    download_reports,
    about_developer,
)

# --------------------------------------------------------------------------
# PAGE CONFIG (must be the first Streamlit command)
# --------------------------------------------------------------------------
st.set_page_config(
    page_title="ResumeXtract AI Pro",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)


def load_css():
    css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
    try:
        with open(css_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning("Style sheet not found — the app will run with default Streamlit styling.")


load_css()
init_session_state()

# --------------------------------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------------------------------
PAGES = {
    "🏠 Home": home,
    "📄 Resume Parser": resume_parser,
    "🎯 ATS Analyzer": ats_analyzer,
    "🧩 Skill Analyzer": skill_analyzer,
    "📊 Candidate Dashboard": candidate_dashboard,
    "💡 Resume Suggestions": resume_suggestions,
    "⬇️ Download Reports": download_reports,
    "👩‍💻 About Developer": about_developer,
}

with st.sidebar:
    st.markdown(
        """
        <div style="text-align:center; padding: 6px 0 18px 0;">
            <div style="font-size:2rem;">🧠</div>
            <div style="font-weight:800; font-size:1.15rem; color:#F3F4F6;">ResumeXtract</div>
            <div style="font-weight:800; font-size:1.15rem;
                        background: linear-gradient(90deg,#8B5CF6,#22D3EE);
                        -webkit-background-clip:text; -webkit-text-fill-color:transparent;">
                AI Pro
            </div>
            <div style="font-size:0.72rem; color:#9CA3AF; margin-top:4px;">
                by Harshini J
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    selection = st.radio("Navigate", options=list(PAGES.keys()), label_visibility="collapsed")

    st.markdown("<hr style='border-color: rgba(255,255,255,0.1);'>", unsafe_allow_html=True)

    resumes_parsed = len(st.session_state.get("resumes", []))
    st.markdown(
        f"""
        <div style="font-size:0.8rem; color:#9CA3AF; padding: 6px 4px;">
            📁 Resumes in session: <b style="color:#22D3EE;">{resumes_parsed}</b>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div style="font-size:0.72rem; color:#6B7280; padding: 16px 4px 4px 4px;">
            ResumeXtract AI Pro v1.0<br>
            Internship Submission Build
        </div>
        """,
        unsafe_allow_html=True,
    )

# --------------------------------------------------------------------------
# ROUTE TO SELECTED PAGE
# --------------------------------------------------------------------------
try:
    PAGES[selection].render()
except Exception as exc:  # pragma: no cover — final safety net for a polished UX
    st.error(
        "Something went wrong while rendering this page. "
        "Please try re-uploading your resume or refreshing the app."
    )
    with st.expander("Technical details"):
        st.exception(exc)

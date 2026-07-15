"""Home page — landing / overview for ResumeXtract AI Pro."""

import streamlit as st
from modules import ui_components as ui


def render():
    ui.hero(
        title="ResumeXtract <span class='gradient-text'>AI Pro</span>",
        subtitle="AI-powered resume analysis, parsing, and ATS intelligence platform — "
                 "extract, score, and benchmark resumes in seconds.",
    )

    cols = st.columns(4)
    stats = [
        ("8", "Analysis Pages"),
        ("15+", "Premium Features"),
        ("100%", "On-Device Parsing"),
        ("PDF", "Supported Format"),
    ]
    for c, (value, label) in zip(cols, stats):
        with c:
            ui.stat_card(value, label)

    ui.divider()

    st.markdown("#### What you can do here")
    feature_cols = st.columns(3)
    features = [
        ("📄", "Parse Resumes", "Upload one or many PDF resumes and instantly extract structured "
                                 "candidate data — contact info, skills, education, experience, and more."),
        ("🎯", "ATS Analyzer", "Get a transparent, explainable ATS compatibility score with a full "
                                "breakdown of what's helping and hurting your resume."),
        ("🧩", "Skill Analyzer", "See your skills categorized, matched against real job roles, and "
                                  "discover exactly which in-demand skills you're missing."),
        ("📊", "Candidate Dashboard", "Compare multiple candidates side-by-side, search, filter, and "
                                       "rank resumes by ATS score or strength."),
        ("💡", "Smart Suggestions", "Receive rule-based, actionable improvement tips tailored to each "
                                     "resume's specific gaps."),
        ("⬇️", "Export Reports", "Download parsed data as CSV or JSON — ready for spreadsheets, "
                                  "databases, or downstream pipelines."),
    ]
    for i, (icon, title, desc) in enumerate(features):
        with feature_cols[i % 3]:
            ui.glass_card_open()
            st.markdown(f"#### {icon} {title}")
            st.markdown(f"<span class='muted small'>{desc}</span>", unsafe_allow_html=True)
            ui.glass_card_close()

    ui.divider()

    ui.glass_card_open()
    left, right = st.columns([2, 1])
    with left:
        st.markdown("#### 🚀 Get Started")
        st.markdown(
            "<span class='muted'>Head to the <b>Resume Parser</b> page from the sidebar, "
            "upload one or more PDF resumes, and ResumeXtract AI Pro will handle the rest — "
            "parsing, scoring, and generating insights automatically.</span>",
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            "<div style='text-align:center; padding-top:10px;'>"
            "<span class='hero-badge'>Internship-Ready Build</span></div>",
            unsafe_allow_html=True,
        )
    ui.glass_card_close()

    ui.footer()

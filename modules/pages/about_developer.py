"""About Developer page — project & developer branding."""

import streamlit as st
from modules import ui_components as ui


def render():
    st.markdown(
        """
        <div class="hero-wrap">
            <span class="hero-badge">About the Developer</span>
            <div class="hero-title gradient-text">Harshini J</div>
            <p class="hero-sub">B.Tech CSE (Applied AI) &nbsp;·&nbsp; Building AI-powered tools for real-world impact</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        ui.glass_card_open()
        st.markdown("#### 👩‍💻 Developer Profile")
        st.markdown(
            """
            **Name:** Harshini J
            **Degree:** B.Tech CSE (Applied AI)
            **GitHub:** [github.com/harshinijs138-svg](https://github.com/harshinijs138-svg)

            Passionate about applying AI and NLP to solve practical problems —
            ResumeXtract AI Pro was built to bring recruiter-grade resume
            intelligence to every job seeker, free and open-source.
            """
        )
        ui.glass_card_close()

    with col2:
        ui.glass_card_open()
        st.markdown("#### 🧠 About This Project")
        st.markdown(
            """
            **ResumeXtract AI Pro** is an end-to-end resume parsing and ATS
            intelligence platform built with Python and Streamlit. It combines
            rule-based NLP (regex + keyword modeling) with an interactive,
            premium dashboard experience to help candidates understand and
            improve their resumes before they ever reach a recruiter's inbox.

            Built as an internship-ready portfolio project demonstrating
            skills in **Python, data extraction, text processing, data
            visualization, and full-stack app design.**
            """
        )
        ui.glass_card_close()

    ui.divider()

    st.markdown("#### 🛠️ Tech Stack")
    stack_cols = st.columns(4)
    stack = [
        ("🐍", "Python", "Core application logic"),
        ("🎈", "Streamlit", "Interactive web UI"),
        ("📑", "pdfplumber / PyPDF2", "PDF text extraction"),
        ("📊", "Plotly / Pandas", "Data analysis & visualization"),
    ]
    for c, (icon, name, desc) in zip(stack_cols, stack):
        with c:
            ui.glass_card_open()
            st.markdown(f"<div style='text-align:center; font-size:1.8rem;'>{icon}</div>", unsafe_allow_html=True)
            st.markdown(f"<div style='text-align:center; font-weight:700;'>{name}</div>", unsafe_allow_html=True)
            st.markdown(f"<div style='text-align:center;' class='small muted'>{desc}</div>", unsafe_allow_html=True)
            ui.glass_card_close()

    ui.divider()

    ui.glass_card_open()
    st.markdown("#### ✨ Core Capabilities")
    st.markdown(
        """
        - Multi-resume PDF upload & batch parsing
        - Regex-based contact, skill, and section extraction
        - Explainable ATS compatibility scoring
        - Resume strength meter with weighted category breakdown
        - Job-role skill matching & missing skill detection
        - Skill category visualization & keyword frequency analysis
        - Rule-based improvement suggestions & AI-style candidate summaries
        - Candidate dashboard with search, filter, and side-by-side comparison
        - CSV & JSON export for downstream use
        """
    )
    ui.glass_card_close()

    st.markdown(
        """
        <div style="text-align:center; padding: 20px 0;">
            <a href="https://github.com/harshinijs138-svg" target="_blank">
                <span class="chip" style="font-size:0.95rem; padding:9px 20px;">⭐ View on GitHub</span>
            </a>
        </div>
        """,
        unsafe_allow_html=True,
    )

    ui.footer()

"""Skill Analyzer page — category breakdown, job role match, missing skills, keyword frequency."""

import streamlit as st

from modules import ui_components as ui
from modules.charts import skill_category_pie, job_match_donut, keyword_frequency_chart
from modules.ats_scorer import job_match_score, skill_category_breakdown, keyword_frequency
from modules.skill_data import JOB_ROLES
from modules.utils import resume_display_label


def render():
    st.markdown("## 🧩 Skill Analyzer")
    st.markdown(
        "<span class='muted'>Understand your skill mix, benchmark against real job roles, "
        "and discover exactly what's missing.</span>",
        unsafe_allow_html=True,
    )
    st.write("")

    if not st.session_state.resumes:
        ui.empty_state("No resumes parsed yet. Go to the Resume Parser page to upload one.", icon="📭")
        return

    labels = [resume_display_label(r, i) for i, r in enumerate(st.session_state.resumes)]
    idx = st.selectbox(
        "Select a resume",
        options=list(range(len(labels))),
        format_func=lambda i: labels[i],
        index=min(st.session_state.active_resume_idx, len(labels) - 1),
        key="skill_analyzer_select",
    )
    resume = st.session_state.resumes[idx]

    if resume.get("error"):
        ui.error_box(resume["error"])
        return

    skills = resume.get("skills", [])

    col1, col2 = st.columns([1, 1])
    with col1:
        ui.glass_card_open()
        st.plotly_chart(skill_category_pie(skill_category_breakdown(skills)),
                         use_container_width=True, config={"displayModeBar": False})
        ui.glass_card_close()

    with col2:
        ui.glass_card_open()
        st.markdown("#### 🎯 Job Role Match")
        job_role = st.selectbox("Target job role", options=list(JOB_ROLES.keys()),
                                 key="job_role_select")
        st.session_state.selected_job_role = job_role
        match = job_match_score(skills, job_role)
        st.plotly_chart(job_match_donut(match["match_percent"]),
                         use_container_width=True, config={"displayModeBar": False})
        st.markdown(f"<div class='small muted' style='text-align:center;'>"
                    f"{len(match['matched_skills'])} of {match['required_total']} required skills matched</div>",
                    unsafe_allow_html=True)
        ui.glass_card_close()

    st.markdown("#### ✅ Matched Skills")
    ui.glass_card_open()
    ui.chip_list([s.title() for s in match["matched_skills"]], style="matched")
    ui.glass_card_close()

    st.markdown("#### 🚫 Missing Skills for This Role")
    ui.glass_card_open()
    if match["missing_skills"]:
        ui.chip_list([s.title() for s in match["missing_skills"]], style="missing")
        st.markdown(
            "<p class='small muted' style='margin-top:10px;'>Adding these skills (if applicable) "
            "could significantly improve your match score for this role.</p>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown("<span class='muted'>Great news — no missing skills detected for this role!</span>",
                    unsafe_allow_html=True)
    ui.glass_card_close()

    if match["extra_skills"]:
        with st.expander("✨ Additional Skills Beyond This Role's Requirements"):
            ui.chip_list([s.title() for s in match["extra_skills"]])

    ui.divider()

    st.markdown("#### 🔑 Keyword Frequency Analysis")
    ui.glass_card_open()
    freq = keyword_frequency(resume.get("raw_text", ""), top_n=15)
    if freq:
        st.plotly_chart(keyword_frequency_chart(freq), use_container_width=True,
                         config={"displayModeBar": False})
    else:
        st.markdown("<span class='muted'>Not enough text to compute keyword frequency.</span>",
                    unsafe_allow_html=True)
    ui.glass_card_close()

    ui.footer()

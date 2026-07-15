"""ATS Analyzer page — ATS score, breakdown, resume strength meter."""

import streamlit as st

from modules import ui_components as ui
from modules.charts import gauge_chart, breakdown_bar_chart
from modules.utils import resume_display_label


def render():
    st.markdown("## 🎯 ATS Analyzer")
    st.markdown(
        "<span class='muted'>A transparent, explainable ATS compatibility score — "
        "see exactly which factors are helping or hurting each resume.</span>",
        unsafe_allow_html=True,
    )
    st.write("")

    if not st.session_state.resumes:
        ui.empty_state("No resumes parsed yet. Go to the Resume Parser page to upload one.", icon="📭")
        return

    valid_resumes = [r for r in st.session_state.resumes if not r.get("error")]
    if not valid_resumes:
        ui.empty_state("No successfully parsed resumes available for analysis.", icon="⚠️")
        return

    labels = [resume_display_label(r, i) for i, r in enumerate(st.session_state.resumes)]
    idx = st.selectbox(
        "Select a resume to analyze",
        options=list(range(len(labels))),
        format_func=lambda i: labels[i],
        index=min(st.session_state.active_resume_idx, len(labels) - 1),
    )
    resume = st.session_state.resumes[idx]

    if resume.get("error"):
        ui.error_box(resume["error"])
        return

    col1, col2 = st.columns([1, 1.4])
    with col1:
        ui.glass_card_open()
        st.plotly_chart(gauge_chart(resume.get("ats_score", 0), "ATS Compatibility Score"),
                         use_container_width=True, config={"displayModeBar": False})
        st.markdown(f"<div style='text-align:center;' class='muted'>{resume.get('ats_verdict', '')}</div>",
                    unsafe_allow_html=True)
        ui.glass_card_close()

    with col2:
        ui.glass_card_open()
        st.markdown("#### Score Breakdown")
        st.plotly_chart(breakdown_bar_chart(resume.get("ats_breakdown", {})),
                         use_container_width=True, config={"displayModeBar": False})
        ui.glass_card_close()

    st.markdown("#### 💪 Resume Strength Meter")
    ui.glass_card_open()
    st.markdown(f"**Overall Strength:** {resume.get('strength_score', 0)}/100 "
                f"&nbsp;·&nbsp; **Rating:** {resume.get('strength_label', 'N/A')}")
    ui.custom_progress_bar(resume.get("strength_score", 0))
    st.write("")
    max_weights = {
        "Contact Info": 10, "Skills": 20, "Experience": 25,
        "Projects": 20, "Education": 15, "Certifications": 10,
    }
    breakdown = resume.get("strength_breakdown", {})
    cols = st.columns(len(breakdown)) if breakdown else []
    for c, (label, val) in zip(cols, breakdown.items()):
        with c:
            max_w = max_weights.get(label, 20)
            pct = int(round((val / max_w) * 100)) if max_w else 0
            st.markdown(f"<div class='small muted' style='text-align:center;'>{label} ({val}/{max_w})</div>", unsafe_allow_html=True)
            ui.custom_progress_bar(pct)
    ui.glass_card_close()

    ui.divider()
    st.markdown("#### 📋 What the ATS Score Means")
    ui.glass_card_open()
    st.markdown(
        """
- **85–100 · Excellent** — Highly ATS-compatible, well-structured, and keyword-rich.
- **70–84 · Good** — Solid resume, minor tweaks will push it higher.
- **50–69 · Fair** — Several important sections or signals are missing.
- **Below 50 · Needs Work** — High risk of being filtered out by ATS software.

*Note: This score is a rule-based simulation designed for educational and self-improvement
purposes. Real-world ATS systems vary by vendor and configuration.*
        """
    )
    ui.glass_card_close()

    ui.footer()

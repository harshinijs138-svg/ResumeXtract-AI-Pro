"""Resume Suggestions page — rule-based improvement tips + candidate summary generator."""

import streamlit as st

from modules import ui_components as ui
from modules.ats_scorer import generate_suggestions, generate_candidate_summary
from modules.utils import resume_display_label

CATEGORY_ICONS = {
    "Contact": "☎️", "Branding": "🔗", "Skills": "🧩", "Projects": "🛠️",
    "Certifications": "📜", "Language": "✍️", "Impact": "📈", "Length": "📏",
    "Great Job": "🎉",
}


def render():
    st.markdown("## 💡 Resume Suggestions")
    st.markdown(
        "<span class='muted'>Actionable, rule-based tips to strengthen your resume — "
        "plus an auto-generated candidate summary.</span>",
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
        key="suggestions_select",
    )
    resume = st.session_state.resumes[idx]

    if resume.get("error"):
        ui.error_box(resume["error"])
        return

    ats_result = {
        "score": resume.get("ats_score", 0),
        "breakdown": resume.get("ats_breakdown", {}),
        "verdict": resume.get("ats_verdict", ""),
    }
    strength_result = {
        "total": resume.get("strength_score", 0),
        "label": resume.get("strength_label", ""),
    }

    st.markdown("#### 🤖 AI-Generated Candidate Summary")
    ui.glass_card_open()
    summary = generate_candidate_summary(resume, ats_result, strength_result)
    st.markdown(summary)
    ui.glass_card_close()

    st.markdown("#### 🛠️ Improvement Suggestions")
    suggestions = generate_suggestions(resume, ats_result)
    for category, tip in suggestions:
        icon = CATEGORY_ICONS.get(category, "💡")
        ui.glass_card_open()
        st.markdown(f"**{icon} {category}**")
        st.markdown(f"<span class='muted'>{tip}</span>", unsafe_allow_html=True)
        ui.glass_card_close()

    ui.footer()

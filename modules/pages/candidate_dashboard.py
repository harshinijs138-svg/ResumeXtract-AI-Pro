"""Candidate Dashboard page — search, filter, and compare all parsed resumes."""

import streamlit as st

from modules import ui_components as ui
from modules.charts import comparison_bar_chart
from modules.utils import truncate


def render():
    st.markdown("## 📊 Candidate Dashboard")
    st.markdown(
        "<span class='muted'>Browse, search, filter, and compare every resume parsed in this session.</span>",
        unsafe_allow_html=True,
    )
    st.write("")

    resumes = st.session_state.resumes
    if not resumes:
        ui.empty_state("No resumes parsed yet. Go to the Resume Parser page to upload some.", icon="📭")
        return

    valid = [r for r in resumes if not r.get("error")]

    # ---- Top stats ----
    c1, c2, c3, c4 = st.columns(4)
    avg_ats = round(sum(r.get("ats_score", 0) for r in valid) / len(valid)) if valid else 0
    avg_strength = round(sum(r.get("strength_score", 0) for r in valid) / len(valid)) if valid else 0
    with c1:
        ui.stat_card(len(resumes), "Total Resumes")
    with c2:
        ui.stat_card(len(valid), "Successfully Parsed")
    with c3:
        ui.stat_card(f"{avg_ats}", "Avg ATS Score")
    with c4:
        ui.stat_card(f"{avg_strength}", "Avg Resume Strength")

    ui.divider()

    # ---- Search / filter ----
    search_col, sort_col = st.columns([2, 1])
    with search_col:
        query = st.text_input("🔍 Search by name, skill, or filename", "")
    with sort_col:
        sort_by = st.selectbox("Sort by", ["ATS Score (High-Low)", "Strength (High-Low)", "Name (A-Z)"])

    filtered = valid
    if query:
        q = query.lower()
        filtered = [
            r for r in valid
            if q in (r.get("name") or "").lower()
            or q in (r.get("filename") or "").lower()
            or any(q in s for s in r.get("skills", []))
        ]

    if sort_by == "ATS Score (High-Low)":
        filtered = sorted(filtered, key=lambda r: r.get("ats_score", 0), reverse=True)
    elif sort_by == "Strength (High-Low)":
        filtered = sorted(filtered, key=lambda r: r.get("strength_score", 0), reverse=True)
    else:
        filtered = sorted(filtered, key=lambda r: (r.get("name") or "").lower())

    st.markdown(f"#### 👥 Candidates ({len(filtered)})")

    if not filtered:
        ui.empty_state("No candidates match your search.", icon="🔎")
    else:
        for i, r in enumerate(filtered):
            ui.glass_card_open()
            top_l, top_r = st.columns([3, 1])
            with top_l:
                st.markdown(f"##### {r.get('name', 'Unknown')}")
                st.markdown(f"<span class='small muted'>{r.get('filename','')} · "
                            f"{r.get('email','Not found')} · {r.get('phone','Not found')}</span>",
                            unsafe_allow_html=True)
            with top_r:
                st.markdown(
                    f"<div style='text-align:right;'>"
                    f"<span class='chip'>ATS {r.get('ats_score',0)}</span>"
                    f"<span class='chip'>Strength {r.get('strength_score',0)}</span></div>",
                    unsafe_allow_html=True,
                )
            skills_preview = ", ".join([s.title() for s in r.get("skills", [])[:8]])
            st.markdown(f"<span class='small muted'>**Top Skills:** {skills_preview or 'None detected'}</span>",
                        unsafe_allow_html=True)
            with st.expander("View summary"):
                st.markdown(f"**Education:** {truncate(r.get('education',''), 200)}")
                st.markdown(f"**Experience:** {truncate(r.get('experience',''), 200)}")
                st.markdown(f"**Projects:** {truncate(r.get('projects',''), 200)}")
            ui.glass_card_close()

    ui.divider()

    # ---- Compare candidates ----
    st.markdown("#### ⚖️ Compare Candidates")
    if len(valid) < 2:
        st.markdown("<span class='muted'>Parse at least two resumes to enable comparison.</span>",
                    unsafe_allow_html=True)
    else:
        names = [r.get("name", f"Candidate {i+1}") for i, r in enumerate(valid)]
        selected = st.multiselect("Select candidates to compare", options=names,
                                   default=names[:min(3, len(names))])
        chosen = [r for r in valid if r.get("name") in selected]
        if chosen:
            ui.glass_card_open()
            st.plotly_chart(
                comparison_bar_chart(
                    [r.get("name") for r in chosen],
                    [r.get("ats_score", 0) for r in chosen],
                    [r.get("strength_score", 0) for r in chosen],
                ),
                use_container_width=True, config={"displayModeBar": False},
            )
            ui.glass_card_close()

            comp_rows = []
            for r in chosen:
                comp_rows.append({
                    "Name": r.get("name"),
                    "ATS Score": r.get("ats_score", 0),
                    "Strength": r.get("strength_score", 0),
                    "Skill Count": len(r.get("skills", [])),
                    "Has Projects": "Yes" if r.get("projects") not in (None, "Not found") else "No",
                    "Has Experience": "Yes" if r.get("experience") not in (None, "Not found") else "No",
                })
            st.dataframe(comp_rows, use_container_width=True, hide_index=True)

    ui.footer()

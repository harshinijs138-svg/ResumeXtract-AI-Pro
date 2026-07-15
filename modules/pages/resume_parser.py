"""Resume Parser page — upload PDFs and view structured extraction results."""

import streamlit as st

from modules import ui_components as ui
from modules.parser import parse_resume
from modules.ats_scorer import calculate_ats_score, calculate_resume_strength
from modules.utils import resume_display_label


def _process_uploaded_files(uploaded_files):
    existing_names = {r["filename"] for r in st.session_state.resumes}
    new_count = 0
    for f in uploaded_files:
        if f.name in existing_names:
            continue
        file_bytes = f.read()
        parsed = parse_resume(f.name, file_bytes)

        if not parsed.get("error"):
            ats = calculate_ats_score(parsed)
            strength = calculate_resume_strength(parsed)
            parsed["ats_score"] = ats["score"]
            parsed["ats_breakdown"] = ats["breakdown"]
            parsed["ats_verdict"] = ats["verdict"]
            parsed["strength_score"] = strength["total"]
            parsed["strength_label"] = strength["label"]
            parsed["strength_breakdown"] = strength["breakdown"]
        else:
            parsed["ats_score"] = 0
            parsed["strength_score"] = 0

        st.session_state.resumes.append(parsed)
        new_count += 1
    return new_count


def render():
    st.markdown("## 📄 Resume Parser")
    st.markdown(
        "<span class='muted'>Upload one or more PDF resumes. ResumeXtract AI Pro extracts "
        "contact details, skills, education, experience, projects, and certifications automatically.</span>",
        unsafe_allow_html=True,
    )
    st.write("")

    uploaded_files = st.file_uploader(
        "Upload PDF resume(s)",
        type=["pdf"],
        accept_multiple_files=True,
        help="You can select multiple PDF files at once for batch parsing.",
    )

    col_a, col_b = st.columns([1, 1])
    with col_a:
        parse_clicked = st.button("🚀 Parse Resume(s)", use_container_width=True)
    with col_b:
        if st.button("🗑️ Clear All Parsed Resumes", use_container_width=True):
            st.session_state.resumes = []
            st.session_state.active_resume_idx = 0
            st.rerun()

    if parse_clicked:
        if not uploaded_files:
            ui.error_box("Please upload at least one PDF resume before parsing.")
        else:
            with st.spinner("Extracting and analyzing resume content..."):
                added = _process_uploaded_files(uploaded_files)
            if added:
                st.success(f"Successfully parsed {added} resume(s).")
            else:
                st.info("These file(s) were already parsed in this session.")

    ui.divider()

    if not st.session_state.resumes:
        ui.empty_state("No resumes parsed yet. Upload a PDF above to get started.", icon="📭")
        return

    labels = [resume_display_label(r, i) for i, r in enumerate(st.session_state.resumes)]
    st.session_state.active_resume_idx = st.selectbox(
        "Select a parsed resume to view",
        options=list(range(len(labels))),
        format_func=lambda i: labels[i],
        index=min(st.session_state.active_resume_idx, len(labels) - 1),
    )

    resume = st.session_state.resumes[st.session_state.active_resume_idx]

    if resume.get("error"):
        ui.error_box(resume["error"])
        return

    # ---- Contact Info Card ----
    st.markdown("#### 👤 Candidate Overview")
    ui.glass_card_open()
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"**Name**  \n{resume['name']}")
        st.markdown(f"**Email**  \n{resume['email']}")
    with c2:
        st.markdown(f"**Phone**  \n{resume['phone']}")
        st.markdown(f"**Word Count**  \n{resume['word_count']}")
    with c3:
        linkedin = resume["linkedin"]
        github = resume["github"]
        st.markdown(f"**LinkedIn**  \n{'[View Profile](' + linkedin + ')' if linkedin != 'Not found' else 'Not found'}")
        st.markdown(f"**GitHub**  \n{'[View Profile](' + github + ')' if github != 'Not found' else 'Not found'}")
    ui.glass_card_close()

    # ---- Quick Score Snapshot ----
    q1, q2 = st.columns(2)
    with q1:
        ui.glass_card_open()
        st.markdown("**ATS Score**")
        ui.custom_progress_bar(resume.get("ats_score", 0))
        ui.glass_card_close()
    with q2:
        ui.glass_card_open()
        st.markdown("**Resume Strength**")
        ui.custom_progress_bar(resume.get("strength_score", 0))
        ui.glass_card_close()

    # ---- Skills Card ----
    st.markdown("#### 🧩 Extracted Skills")
    ui.glass_card_open()
    if resume["skills"]:
        ui.chip_list([s.title() for s in resume["skills"]])
    else:
        st.markdown("<span class='muted'>No known skills detected. Consider adding a dedicated Skills section.</span>", unsafe_allow_html=True)
    ui.glass_card_close()

    # ---- Section Tabs ----
    tab1, tab2, tab3, tab4 = st.tabs(["🎓 Education", "💼 Experience", "🛠️ Projects", "📜 Certifications"])
    with tab1:
        ui.glass_card_open()
        st.markdown(resume["education"] if resume["education"] else "Not found")
        ui.glass_card_close()
    with tab2:
        ui.glass_card_open()
        st.markdown(resume["experience"] if resume["experience"] else "Not found")
        ui.glass_card_close()
    with tab3:
        ui.glass_card_open()
        st.markdown(resume["projects"] if resume["projects"] else "Not found")
        ui.glass_card_close()
    with tab4:
        ui.glass_card_open()
        st.markdown(resume["certifications"] if resume["certifications"] else "Not found")
        ui.glass_card_close()

    with st.expander("🔍 View Raw Extracted Text"):
        st.text_area("Raw text", resume["raw_text"], height=280, label_visibility="collapsed")

    ui.footer()

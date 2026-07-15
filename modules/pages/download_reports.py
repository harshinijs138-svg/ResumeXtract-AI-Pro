"""Download Reports page — export parsed resume data as CSV / JSON."""

import streamlit as st

from modules import ui_components as ui
from modules.utils import resumes_to_dataframe, df_to_csv_bytes, resumes_to_json_bytes, resume_display_label


def render():
    st.markdown("## ⬇️ Download Reports")
    st.markdown(
        "<span class='muted'>Export parsed resume data for use in spreadsheets, "
        "applicant tracking tools, or downstream pipelines.</span>",
        unsafe_allow_html=True,
    )
    st.write("")

    resumes = st.session_state.resumes
    if not resumes:
        ui.empty_state("No resumes parsed yet. Go to the Resume Parser page to upload one.", icon="📭")
        return

    valid = [r for r in resumes if not r.get("error")]

    st.markdown("#### 📦 Export All Parsed Resumes")
    ui.glass_card_open()
    df = resumes_to_dataframe(valid)
    st.dataframe(df, use_container_width=True, hide_index=True)

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            "⬇️ Download All as CSV",
            data=df_to_csv_bytes(df),
            file_name="resumextract_all_candidates.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with col2:
        st.download_button(
            "⬇️ Download All as JSON",
            data=resumes_to_json_bytes(valid),
            file_name="resumextract_all_candidates.json",
            mime="application/json",
            use_container_width=True,
        )
    ui.glass_card_close()

    ui.divider()

    st.markdown("#### 📄 Export a Single Resume")
    labels = [resume_display_label(r, i) for i, r in enumerate(resumes)]
    idx = st.selectbox(
        "Select a resume",
        options=list(range(len(labels))),
        format_func=lambda i: labels[i],
        key="download_select",
    )
    resume = resumes[idx]

    if resume.get("error"):
        ui.error_box(resume["error"])
        return

    ui.glass_card_open()
    single_df = resumes_to_dataframe([resume])
    st.dataframe(single_df, use_container_width=True, hide_index=True)
    col3, col4 = st.columns(2)
    safe_name = (resume.get("name") or "candidate").replace(" ", "_").lower()
    with col3:
        st.download_button(
            "⬇️ Download as CSV",
            data=df_to_csv_bytes(single_df),
            file_name=f"{safe_name}_resume_data.csv",
            mime="text/csv",
            use_container_width=True,
            key="single_csv",
        )
    with col4:
        st.download_button(
            "⬇️ Download as JSON",
            data=resumes_to_json_bytes([resume]),
            file_name=f"{safe_name}_resume_data.json",
            mime="application/json",
            use_container_width=True,
            key="single_json",
        )
    ui.glass_card_close()

    ui.footer()

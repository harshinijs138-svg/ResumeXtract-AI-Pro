"""
ui_components.py
-----------------
Reusable HTML/markdown snippets that give the app its premium glass /
gradient look. Keeping these centralized avoids repeating raw HTML
strings across every page module.
"""

import streamlit as st


def glass_card_open(extra_style: str = ""):
    st.markdown(f'<div class="glass-card-static" style="{extra_style}">', unsafe_allow_html=True)


def glass_card_close():
    st.markdown("</div>", unsafe_allow_html=True)


def section_title(text: str, icon: str = ""):
    st.markdown(f"### {icon} {text}")


def hero(title: str, subtitle: str, badge: str = "AI-Powered Resume Intelligence"):
    st.markdown(
        f"""
        <div class="hero-wrap">
            <span class="hero-badge">{badge}</span>
            <div class="hero-title gradient-text">{title}</div>
            <p class="hero-sub">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def stat_card(value, label: str):
    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-value">{value}</div>
            <div class="stat-label">{label}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def custom_progress_bar(percent: int, label: str = ""):
    percent = max(0, min(100, percent))
    label_html = f'<div class="small muted">{label} — {percent}%</div>' if label else ""
    st.markdown(
        f"""
        {label_html}
        <div class="progress-outer">
            <div class="progress-inner" style="width:{percent}%;"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def chip_list(items: list, style: str = "default"):
    css_class = {
        "default": "chip",
        "missing": "chip missing-chip chip-missing",
        "matched": "chip matched-chip chip-matched",
    }.get(style, "chip")
    if not items:
        st.markdown('<span class="muted small">None detected</span>', unsafe_allow_html=True)
        return
    html = "".join(f'<span class="{css_class}">{item}</span>' for item in items)
    st.markdown(html, unsafe_allow_html=True)


def divider():
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)


def footer():
    st.markdown(
        """
        <div class="footer-note">
            ResumeXtract AI Pro &nbsp;•&nbsp; Built by Harshini J &nbsp;•&nbsp;
            B.Tech CSE (Applied AI) &nbsp;•&nbsp;
            <a href="https://github.com/harshinijs138-svg" target="_blank" style="color:#22D3EE;">GitHub</a>
        </div>
        """,
        unsafe_allow_html=True,
    )


def error_box(message: str):
    st.markdown(
        f"""
        <div class="glass-card-static" style="border-color:rgba(248,113,113,0.5);">
            <span style="color:#FCA5A5; font-weight:600;">⚠ {message}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def empty_state(message: str, icon: str = "📂"):
    st.markdown(
        f"""
        <div class="glass-card-static" style="text-align:center; padding:50px 20px;">
            <div style="font-size:2.4rem;">{icon}</div>
            <p class="muted" style="margin-top:10px;">{message}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

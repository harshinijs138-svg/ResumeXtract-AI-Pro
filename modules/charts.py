"""
charts.py
---------
Centralized Plotly chart builders, themed to match the dark glassmorphism
UI (transparent backgrounds, violet/cyan gradient accents).
"""

import plotly.graph_objects as go
import plotly.express as px

ACCENT_PRIMARY = "#8B5CF6"     # violet
ACCENT_SECONDARY = "#22D3EE"   # cyan
ACCENT_PINK = "#F472B6"
ACCENT_GREEN = "#34D399"
ACCENT_AMBER = "#FBBF24"
FONT_COLOR = "#E5E7EB"

PALETTE = [ACCENT_PRIMARY, ACCENT_SECONDARY, ACCENT_PINK, ACCENT_GREEN, ACCENT_AMBER, "#60A5FA", "#F87171"]


def _apply_dark_layout(fig, height=380):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=FONT_COLOR, family="Inter, sans-serif"),
        margin=dict(l=10, r=10, t=40, b=10),
        height=height,
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    return fig


def gauge_chart(value: int, title: str = "ATS Score") -> go.Figure:
    color = ACCENT_GREEN if value >= 80 else ACCENT_AMBER if value >= 55 else "#F87171"
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={"text": title, "font": {"size": 18, "color": FONT_COLOR}},
        number={"font": {"size": 40, "color": color}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": FONT_COLOR, "tickfont": {"color": FONT_COLOR}},
            "bar": {"color": color},
            "bgcolor": "rgba(255,255,255,0.05)",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 55], "color": "rgba(248,113,113,0.15)"},
                {"range": [55, 80], "color": "rgba(251,191,36,0.15)"},
                {"range": [80, 100], "color": "rgba(52,211,153,0.15)"},
            ],
        },
    ))
    return _apply_dark_layout(fig, height=300)


def breakdown_bar_chart(breakdown: dict, title: str = "Score Breakdown") -> go.Figure:
    labels = list(breakdown.keys())
    values = list(breakdown.values())
    fig = go.Figure(go.Bar(
        x=values, y=labels, orientation="h",
        marker=dict(color=PALETTE[:len(labels)], line=dict(width=0)),
        text=values, textposition="outside",
    ))
    fig.update_layout(title=title, xaxis_title="Points", yaxis=dict(autorange="reversed"))
    return _apply_dark_layout(fig, height=320)


def skill_category_pie(category_counts: dict) -> go.Figure:
    if not category_counts:
        category_counts = {"No skills detected": 1}
    fig = go.Figure(go.Pie(
        labels=list(category_counts.keys()),
        values=list(category_counts.values()),
        hole=0.55,
        marker=dict(colors=PALETTE, line=dict(color="rgba(0,0,0,0)", width=0)),
        textfont=dict(color=FONT_COLOR),
    ))
    fig.update_layout(title="Skill Category Distribution")
    return _apply_dark_layout(fig, height=380)


def keyword_frequency_chart(keyword_counts: list) -> go.Figure:
    if not keyword_counts:
        return _apply_dark_layout(go.Figure(), height=200)
    words = [w for w, c in keyword_counts][::-1]
    counts = [c for w, c in keyword_counts][::-1]
    fig = go.Figure(go.Bar(
        x=counts, y=words, orientation="h",
        marker=dict(color=ACCENT_SECONDARY),
    ))
    fig.update_layout(title="Top Keyword Frequency", xaxis_title="Occurrences")
    return _apply_dark_layout(fig, height=420)


def comparison_bar_chart(names: list, ats_scores: list, strength_scores: list) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Bar(name="ATS Score", x=names, y=ats_scores, marker_color=ACCENT_PRIMARY))
    fig.add_trace(go.Bar(name="Resume Strength", x=names, y=strength_scores, marker_color=ACCENT_SECONDARY))
    fig.update_layout(barmode="group", title="Candidate Comparison", yaxis=dict(range=[0, 100]))
    return _apply_dark_layout(fig, height=420)


def job_match_donut(match_percent: int) -> go.Figure:
    color = ACCENT_GREEN if match_percent >= 70 else ACCENT_AMBER if match_percent >= 40 else "#F87171"
    fig = go.Figure(go.Pie(
        values=[match_percent, 100 - match_percent],
        labels=["Match", "Gap"],
        hole=0.7,
        marker=dict(colors=[color, "rgba(255,255,255,0.08)"]),
        textinfo="none",
        sort=False,
    ))
    fig.add_annotation(text=f"{match_percent}%", showarrow=False, font=dict(size=28, color=color))
    fig.update_layout(showlegend=False, title="Job Role Match")
    return _apply_dark_layout(fig, height=280)

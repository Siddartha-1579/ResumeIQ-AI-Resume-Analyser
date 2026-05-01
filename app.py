"""
app.py  –  AI Resume Analyser
Run with:  streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

from analyzer import analyse_resume, AnalysisResult
from keywords import ROLE_PROFILES

# ─────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Resume Analyser",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────
# CUSTOM CSS  (editorial / dark-accent theme)
# ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Root palette ── */
:root {
    --bg:        #0e0f14;
    --surface:   #16181f;
    --surface2:  #1e2028;
    --border:    #2a2d38;
    --accent:    #6c63ff;
    --accent2:   #ff6584;
    --green:     #22c55e;
    --yellow:    #f59e0b;
    --red:       #ef4444;
    --text:      #e8eaf0;
    --muted:     #8b8fa8;
}

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--bg) !important;
    color: var(--text) !important;
}

/* ── Main container ── */
.block-container { padding: 1.5rem 2rem 3rem; }

/* ── Headings ── */
h1, h2, h3 { font-family: 'Syne', sans-serif !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text) !important; }

/* ── Cards ── */
.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
    transition: border-color .2s;
}
.card:hover { border-color: var(--accent); }

/* ── Score ring wrapper ── */
.score-hero {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 1rem 0;
}
.score-number {
    font-family: 'Syne', sans-serif;
    font-size: 5rem;
    font-weight: 800;
    line-height: 1;
}
.score-label { font-size: .85rem; color: var(--muted); margin-top: .3rem; letter-spacing: .1em; text-transform: uppercase; }

/* ── Grade badge ── */
.grade-badge {
    display: inline-block;
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    padding: .25rem .9rem;
    border-radius: 999px;
    margin-top: .6rem;
}

/* ── Pill tags ── */
.pill {
    display: inline-block;
    font-size: .75rem;
    font-weight: 500;
    padding: .25rem .7rem;
    border-radius: 999px;
    margin: .2rem .15rem;
    white-space: nowrap;
}
.pill-green  { background: #14532d44; color: #4ade80; border: 1px solid #22c55e44; }
.pill-red    { background: #7f1d1d44; color: #f87171; border: 1px solid #ef444444; }
.pill-blue   { background: #1e1b4b44; color: #a5b4fc; border: 1px solid #6c63ff44; }
.pill-yellow { background: #78350f44; color: #fbbf24; border: 1px solid #f59e0b44; }

/* ── Section header ── */
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    letter-spacing: .04em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: .8rem;
    border-bottom: 1px solid var(--border);
    padding-bottom: .4rem;
}

/* ── Progress bar override ── */
[data-testid="stProgress"] > div > div { background: var(--accent) !important; }

/* ── Metric cards ── */
[data-testid="metric-container"] {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: .8rem 1rem !important;
}

/* ── File uploader ── */
[data-testid="stFileUploader"] {
    background: var(--surface2);
    border: 1.5px dashed var(--accent);
    border-radius: 12px;
    padding: 1rem;
}

/* ── Selectbox & buttons ── */
[data-testid="stSelectbox"] div,
.stButton > button {
    border-radius: 10px !important;
}
.stButton > button {
    background: var(--accent) !important;
    color: white !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    border: none !important;
    padding: .6rem 1.8rem !important;
    transition: opacity .2s !important;
}
.stButton > button:hover { opacity: .85 !important; }

/* ── Info / warn boxes ── */
.info-box {
    background: #1e1b4b55;
    border-left: 3px solid var(--accent);
    border-radius: 0 10px 10px 0;
    padding: .8rem 1rem;
    margin: .5rem 0;
    font-size: .92rem;
}
.warn-box {
    background: #78350f33;
    border-left: 3px solid var(--yellow);
    border-radius: 0 10px 10px 0;
    padding: .8rem 1rem;
    margin: .5rem 0;
    font-size: .92rem;
}

/* ── Hero banner ── */
.hero {
    background: linear-gradient(135deg, #1a1040 0%, #0e0f14 60%);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -40px; right: -40px;
    width: 200px; height: 200px;
    border-radius: 50%;
    background: radial-gradient(circle, #6c63ff33, transparent 70%);
}

/* ── Spinner ── */
[data-testid="stSpinner"] { color: var(--accent) !important; }

/* Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────

def _grade(score: float) -> tuple[str, str]:
    """Return (letter, css-color) based on score."""
    if score >= 80: return "A", "#22c55e"
    if score >= 65: return "B", "#6c63ff"
    if score >= 50: return "C", "#f59e0b"
    if score >= 35: return "D", "#fb923c"
    return "F", "#ef4444"


def _pills(items: list[str], kind: str) -> str:
    return " ".join(f'<span class="pill pill-{kind}">{i}</span>' for i in items)


def _radar_chart(r: AnalysisResult) -> go.Figure:
    categories = ["Core Skills", "Tools", "Soft Skills", "Bonus", "Quality"]
    values = [
        r.core_skills_score,
        r.tools_score,
        r.soft_skills_score,
        r.bonus_score,
        r.formatting_score,
    ]
    fig = go.Figure(go.Scatterpolar(
        r=values + [values[0]],
        theta=categories + [categories[0]],
        fill='toself',
        fillcolor='rgba(108,99,255,0.15)',
        line=dict(color='#6c63ff', width=2),
        marker=dict(size=6, color='#6c63ff'),
    ))
    fig.update_layout(
        polar=dict(
            bgcolor='rgba(0,0,0,0)',
            radialaxis=dict(visible=True, range=[0, 100],
                            gridcolor='#2a2d38', tickfont=dict(color='#8b8fa8', size=10)),
            angularaxis=dict(gridcolor='#2a2d38', tickfont=dict(color='#e8eaf0', size=11)),
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=20, b=20, l=30, r=30),
        showlegend=False,
    )
    return fig


def _bar_breakdown(r: AnalysisResult) -> go.Figure:
    labels = list(r.score_breakdown.keys())
    vals = list(r.score_breakdown.values())
    max_vals = [float(k.split("(")[1].split("%")[0]) for k in labels]  # weight %

    colors = ['#6c63ff', '#22c55e', '#f59e0b', '#ff6584', '#38bdf8']
    fig = go.Figure()
    for i, (lbl, val, mv, col) in enumerate(zip(labels, vals, max_vals, colors)):
        fig.add_trace(go.Bar(
            y=[lbl], x=[val], orientation='h',
            name=lbl, marker_color=col,
            text=[f"{val:.1f} / {mv:.0f}"], textposition='inside',
            textfont=dict(color='white', size=11),
        ))
    fig.update_layout(
        barmode='stack',
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=5, b=5, l=10, r=10),
        xaxis=dict(range=[0, 100], gridcolor='#2a2d38', tickfont=dict(color='#8b8fa8')),
        yaxis=dict(tickfont=dict(color='#e8eaf0', size=11)),
        height=220,
    )
    return fig


def _ats_gauge(pct: float) -> go.Figure:
    color = "#22c55e" if pct >= 70 else "#f59e0b" if pct >= 45 else "#ef4444"
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=pct,
        number=dict(suffix="%", font=dict(color=color, size=36, family="Syne")),
        gauge=dict(
            axis=dict(range=[0, 100], tickcolor='#2a2d38',
                      tickfont=dict(color='#8b8fa8', size=10)),
            bar=dict(color=color, thickness=.55),
            bgcolor='rgba(0,0,0,0)',
            bordercolor='#2a2d38',
            steps=[
                dict(range=[0, 45], color='#7f1d1d22'),
                dict(range=[45, 70], color='#78350f22'),
                dict(range=[70, 100], color='#14532d22'),
            ],
            threshold=dict(line=dict(color=color, width=2), thickness=.75, value=pct),
        ),
    ))
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=10, b=10, l=20, r=20),
        height=200,
        font=dict(color='#e8eaf0'),
    )
    return fig


# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("""
    <div style="font-family:'Syne',sans-serif; font-size:1.4rem;
                font-weight:800; margin-bottom:.2rem;">
        🎯 ResumeIQ
    </div>
    <div style="color:#8b8fa8; font-size:.8rem; margin-bottom:1.5rem;">
        Recruiter-grade resume analysis
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"],
        help="Text-based PDFs only. Scanned documents may not parse correctly.",
    )

    role = st.selectbox(
        "Target Role",
        options=list(ROLE_PROFILES.keys()),
        help="Select the internship role you are applying for.",
    )

    analyse_btn = st.button("🔍 Analyse Resume", use_container_width=True)

    st.markdown("---")
    st.markdown("""
    <div style="font-size:.78rem; color:#8b8fa8; line-height:1.6;">
    <b style="color:#e8eaf0;">How scoring works</b><br>
    • Core Skills — 40-45 %<br>
    • Tools & Frameworks — 25-30 %<br>
    • Soft Skills — 10 %<br>
    • Bonus / Advanced — 10 %<br>
    • Resume Quality — 10 %
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style="font-size:.75rem; color:#8b8fa8;">
    Built with Streamlit · pdfplumber · Plotly<br>
    <a href="https://github.com" style="color:#6c63ff;">GitHub ↗</a>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# HERO BANNER
# ─────────────────────────────────────────────────────────────

st.markdown("""
<div class="hero">
    <h1 style="font-family:'Syne',sans-serif; font-size:2.2rem;
               font-weight:800; margin:0 0 .4rem;">
        AI Resume Analyser
    </h1>
    <p style="color:#8b8fa8; margin:0; font-size:.95rem;">
        Upload your resume PDF · Select a target role · Get a recruiter-level scorecard
        with ATS match, skill gaps, and personalised improvement tips.
    </p>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# IDLE STATE
# ─────────────────────────────────────────────────────────────

if not uploaded_file:
    col1, col2, col3, col4 = st.columns(4)
    for col, emoji, title, desc in [
        (col1, "📄", "Upload PDF", "Text-based resume in PDF format"),
        (col2, "🎯", "Choose Role", "AI/ML, Data, Web, or CyberSec"),
        (col3, "🤖", "Deep Analysis", "Keyword, ATS & quality scoring"),
        (col4, "💡", "Get Tips", "Personalised suggestions & projects"),
    ]:
        with col:
            st.markdown(f"""
            <div class="card" style="text-align:center;">
                <div style="font-size:2rem;">{emoji}</div>
                <div style="font-family:'Syne',sans-serif;font-weight:700;
                            margin:.4rem 0 .2rem;">{title}</div>
                <div style="color:#8b8fa8;font-size:.82rem;">{desc}</div>
            </div>""", unsafe_allow_html=True)
    st.stop()


# ─────────────────────────────────────────────────────────────
# ANALYSIS
# ─────────────────────────────────────────────────────────────

if not analyse_btn and "result" not in st.session_state:
    st.info("👈 Click **Analyse Resume** in the sidebar to begin.")
    st.stop()

if analyse_btn:
    with st.spinner("Extracting text and running analysis …"):
        try:
            file_bytes = uploaded_file.read()
            result: AnalysisResult = analyse_resume(file_bytes, role)
            st.session_state["result"] = result
        except ValueError as e:
            st.error(f"**PDF Error:** {e}")
            st.stop()
        except Exception as e:
            st.error(f"**Unexpected error:** {e}")
            st.stop()

result: AnalysisResult = st.session_state["result"]
grade, grade_color = _grade(result.total_score)

# ─────────────────────────────────────────────────────────────
# ROW 1 — Score hero + radar + breakdown
# ─────────────────────────────────────────────────────────────

col_score, col_radar, col_bar = st.columns([1, 1.3, 1.8])

with col_score:
    st.markdown(f"""
    <div class="card score-hero">
        <div style="font-size:.8rem;color:#8b8fa8;text-transform:uppercase;
                    letter-spacing:.1em;margin-bottom:.5rem;">{role}</div>
        <div class="score-number" style="color:{grade_color};">{result.total_score:.0f}</div>
        <div class="score-label">out of 100</div>
        <span class="grade-badge" style="background:{grade_color}22;
              color:{grade_color};border:1px solid {grade_color}44;">
            Grade {grade}
        </span>
        <div style="margin-top:1rem;font-size:.82rem;color:#8b8fa8;">
            {result.word_count} words · {len(result.sections_found)} sections
        </div>
    </div>
    """, unsafe_allow_html=True)

with col_radar:
    st.markdown('<div class="card" style="padding:.8rem;">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Skill Radar</div>', unsafe_allow_html=True)
    st.plotly_chart(_radar_chart(result), use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

with col_bar:
    st.markdown('<div class="card" style="padding:.8rem;">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Score Breakdown</div>', unsafe_allow_html=True)
    st.plotly_chart(_bar_breakdown(result), use_container_width=True, config={"displayModeBar": False})

    # Mini score table
    df = pd.DataFrame({
        "Component": list(result.score_breakdown.keys()),
        "Score": [f"{v:.1f}" for v in result.score_breakdown.values()],
    })
    st.dataframe(df, hide_index=True, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# ROW 2 — Metrics strip
# ─────────────────────────────────────────────────────────────

m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("Core Skills Match", f"{result.core_skills_score:.0f}%")
m2.metric("Tools Match",       f"{result.tools_score:.0f}%")
m3.metric("ATS Match",         f"{result.ats_match_pct:.0f}%")
m4.metric("Bonus Keywords",    str(len(result.matched_bonus)))
m5.metric("Quality Score",     f"{result.formatting_score:.0f}/100")

st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# ROW 3 — Skills + ATS
# ─────────────────────────────────────────────────────────────

col_skills, col_ats = st.columns([1.6, 1])

with col_skills:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Skills Analysis</div>', unsafe_allow_html=True)

    # Core skills
    st.markdown("**Core Skills — Found ✅**")
    if result.matched_core:
        st.markdown(_pills(result.matched_core, "green"), unsafe_allow_html=True)
    else:
        st.markdown('<span style="color:#8b8fa8;font-size:.85rem;">None detected</span>', unsafe_allow_html=True)

    st.markdown("<br>**Core Skills — Missing ❌**", unsafe_allow_html=True)
    if result.missing_core:
        st.markdown(_pills(result.missing_core, "red"), unsafe_allow_html=True)
    else:
        st.markdown('<span style="color:#22c55e;font-size:.85rem;">All core skills present 🎉</span>', unsafe_allow_html=True)

    st.markdown("<br>**Tools & Frameworks — Found ✅**", unsafe_allow_html=True)
    if result.matched_tools:
        st.markdown(_pills(result.matched_tools, "blue"), unsafe_allow_html=True)
    else:
        st.markdown('<span style="color:#8b8fa8;font-size:.85rem;">None detected</span>', unsafe_allow_html=True)

    st.markdown("<br>**Tools — Missing**", unsafe_allow_html=True)
    if result.missing_tools:
        st.markdown(_pills(result.missing_tools[:12], "yellow"), unsafe_allow_html=True)

    if result.matched_bonus:
        st.markdown("<br>**Bonus / Advanced Keywords ⭐**", unsafe_allow_html=True)
        st.markdown(_pills(result.matched_bonus, "blue"), unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

with col_ats:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">ATS Score</div>', unsafe_allow_html=True)
    st.plotly_chart(_ats_gauge(result.ats_match_pct), use_container_width=True,
                    config={"displayModeBar": False})

    ats_label = (
        "🟢 Strong ATS match" if result.ats_match_pct >= 70
        else "🟡 Moderate — add missing keywords"
        if result.ats_match_pct >= 45
        else "🔴 Low — major keyword gaps"
    )
    st.markdown(f'<div class="info-box">{ats_label}</div>', unsafe_allow_html=True)

    st.markdown("**Keywords found:**")
    if result.ats_keywords_found:
        st.markdown(_pills(result.ats_keywords_found[:10], "green"), unsafe_allow_html=True)

    st.markdown("<br>**Keywords missing:**", unsafe_allow_html=True)
    if result.ats_keywords_missing:
        st.markdown(_pills(result.ats_keywords_missing[:10], "red"), unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# ROW 4 — Suggestions
# ─────────────────────────────────────────────────────────────

col_proj, col_resume = st.columns(2)

with col_proj:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🛠 Project Improvement Ideas</div>', unsafe_allow_html=True)
    for i, tip in enumerate(result.project_suggestions, 1):
        st.markdown(f"""
        <div style="display:flex;gap:.7rem;margin-bottom:.8rem;">
            <span style="background:#6c63ff22;color:#a5b4fc;border-radius:50%;
                         width:24px;height:24px;display:flex;align-items:center;
                         justify-content:center;font-size:.75rem;font-weight:700;
                         flex-shrink:0;">{i}</span>
            <span style="font-size:.88rem;line-height:1.5;">{tip}</span>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col_resume:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">✍ Resume Improvement Tips</div>', unsafe_allow_html=True)
    for i, tip in enumerate(result.resume_suggestions, 1):
        st.markdown(f"""
        <div style="display:flex;gap:.7rem;margin-bottom:.8rem;">
            <span style="background:#ff658422;color:#fb7185;border-radius:50%;
                         width:24px;height:24px;display:flex;align-items:center;
                         justify-content:center;font-size:.75rem;font-weight:700;
                         flex-shrink:0;">{i}</span>
            <span style="font-size:.88rem;line-height:1.5;">{tip}</span>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# ROW 5 — Sections + Quality signals
# ─────────────────────────────────────────────────────────────

col_sec, col_qual = st.columns(2)

with col_sec:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📋 Resume Sections Detected</div>', unsafe_allow_html=True)
    all_sections = ["experience", "education", "skills", "projects",
                    "certifications", "achievements", "summary", "contact"]
    for sec in all_sections:
        present = sec in result.sections_found
        icon = "✅" if present else "❌"
        color = "#22c55e" if present else "#ef4444"
        st.markdown(
            f'<span style="color:{color};font-size:.9rem;">{icon} {sec.title()}</span><br>',
            unsafe_allow_html=True
        )
    if result.sections_missing:
        st.markdown(
            f'<div class="warn-box">Missing recommended sections: '
            f'<b>{", ".join(s.title() for s in result.sections_missing)}</b></div>',
            unsafe_allow_html=True,
        )
    st.markdown('</div>', unsafe_allow_html=True)

with col_qual:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">⚡ Quality Signals</div>', unsafe_allow_html=True)

    st.markdown("**Positive signals found:**")
    if result.positive_signals:
        st.markdown(_pills(result.positive_signals, "green"), unsafe_allow_html=True)
    else:
        st.markdown('<span style="color:#8b8fa8;font-size:.85rem;">None detected — add action verbs and links</span>', unsafe_allow_html=True)

    st.markdown("<br>**Weak language detected:**", unsafe_allow_html=True)
    if result.negative_signals:
        st.markdown(_pills(result.negative_signals, "red"), unsafe_allow_html=True)
        st.markdown(
            '<div class="warn-box">Replace passive phrases with strong action verbs.</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown('<span style="color:#22c55e;font-size:.85rem;">No weak phrases found 🎉</span>', unsafe_allow_html=True)

    # Progress bars for sub-scores
    st.markdown("<br>**Sub-score progress:**", unsafe_allow_html=True)
    for label, val in [
        ("Core Skills", result.core_skills_score),
        ("Tools", result.tools_score),
        ("Soft Skills", result.soft_skills_score),
        ("Bonus", result.bonus_score),
        ("Quality", result.formatting_score),
    ]:
        st.markdown(f'<span style="font-size:.8rem;color:#8b8fa8;">{label}</span>', unsafe_allow_html=True)
        st.progress(int(val) / 100)

    st.markdown('</div>', unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# ROW 6 — Raw text expander
# ─────────────────────────────────────────────────────────────

with st.expander("📄 View Extracted Resume Text"):
    st.text_area("Raw text", result.raw_text, height=300, disabled=True)

# ─────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────

st.markdown("""
<div style="text-align:center;color:#2a2d38;font-size:.78rem;margin-top:2rem;">
    ResumeIQ · AI Resume Analyser · Built with Streamlit
</div>
""", unsafe_allow_html=True)

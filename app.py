import streamlit as st

from resume_analyzer import ResumeAnalysis, analyze_resume
from resume_parser import extract_resume_text
from role_templates import ROLE_TEMPLATES

st.set_page_config(
    page_title="RoleFit · Resume & JD Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        code, pre, .mono {
            font-family: 'JetBrains Mono', monospace !important;
        }

        /* Tighten spacing so primary controls fit cleanly above the fold */
        .block-container {
            padding-top: 1.6rem;
            padding-bottom: 2.2rem;
            max-width: 1220px;
        }

        /* Header block */
        .app-header {
            border-bottom: 1px solid rgba(148, 163, 184, 0.22);
            padding-bottom: 0.9rem;
            margin-bottom: 1.25rem;
        }
        .app-title {
            font-size: 1.85rem;
            font-weight: 700;
            letter-spacing: -0.025em;
            margin: 0;
            line-height: 1.2;
        }
        .app-subtitle {
            color: #94a3b8;
            font-size: 0.95rem;
            margin-top: 0.3rem;
            margin-bottom: 0;
            line-height: 1.45;
        }

        /* Score & verdict surface */
        .score-card {
            border: 1px solid rgba(148, 163, 184, 0.25);
            border-radius: 14px;
            padding: 1.2rem 1.35rem;
            background: rgba(148, 163, 184, 0.04);
            margin-bottom: 1rem;
        }
        .score-number {
            font-family: 'JetBrains Mono', monospace;
            font-size: 2.35rem;
            font-weight: 600;
            line-height: 1.05;
            letter-spacing: -0.03em;
        }
        .score-label {
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #94a3b8;
            font-weight: 600;
            margin-bottom: 0.4rem;
        }
        .muted-copy {
            color: #94a3b8;
            font-size: 0.9rem;
            line-height: 1.5;
        }
        .verdict-pill {
            display: inline-block;
            padding: 0.28rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            margin-top: 0.45rem;
        }
        .verdict-strong {
            background: rgba(45, 212, 191, 0.14);
            color: #5eead4;
            border: 1px solid rgba(45, 212, 191, 0.32);
        }
        .verdict-moderate {
            background: rgba(251, 191, 36, 0.14);
            color: #fcd34d;
            border: 1px solid rgba(251, 191, 36, 0.32);
        }
        .verdict-low {
            background: rgba(248, 113, 113, 0.14);
            color: #fca5a5;
            border: 1px solid rgba(248, 113, 113, 0.32);
        }

        /* Skill & keyword pills */
        .chip-wrap {
            display: flex;
            flex-wrap: wrap;
            gap: 0.42rem;
            margin: 0.45rem 0 1rem 0;
        }
        .chip-skill {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.78rem;
            padding: 0.28rem 0.6rem;
            border-radius: 8px;
            background: rgba(148, 163, 184, 0.08);
            border: 1px solid rgba(148, 163, 184, 0.28);
        }
        .chip-missing {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.78rem;
            padding: 0.28rem 0.6rem;
            border-radius: 8px;
            background: rgba(251, 191, 36, 0.12);
            color: #fcd34d;
            border: 1px solid rgba(251, 191, 36, 0.3);
        }

        /* Editorial summary block */
        .summary-box {
            border-left: 3px solid #2dd4bf;
            padding: 0.95rem 1.15rem;
            border-radius: 0 10px 10px 0;
            background: rgba(45, 212, 191, 0.06);
            line-height: 1.65;
            font-size: 0.96rem;
            margin-bottom: 1rem;
        }

        /* Structured entry cards */
        .entry-card {
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 12px;
            padding: 0.9rem 1.1rem;
            margin-bottom: 0.75rem;
        }
        .entry-title {
            font-weight: 600;
            font-size: 0.98rem;
        }
        .entry-meta {
            font-size: 0.84rem;
            color: #94a3b8;
            margin-bottom: 0.45rem;
        }

        /* Primary button polish */
        div.stButton > button[kind="primary"] {
            border-radius: 10px;
            font-weight: 600;
            padding: 0.55rem 1rem;
            margin-top: 0.2rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def get_verdict(score: int) -> tuple[str, str]:
    if score >= 75:
        return "Strong Alignment", "verdict-strong"
    if score >= 50:
        return "Moderate Alignment · Gaps to Close", "verdict-moderate"
    return "Low Alignment · Heavy Tailoring Needed", "verdict-low"


def format_report_markdown(analysis: ResumeAnalysis) -> str:
    """Formats structured analysis into a clean downloadable Markdown report."""
    lines = [
        "# Resume Alignment Report",
        "",
        f"- **Candidate:** {analysis.candidate_name or 'Not specified'}",
        f"- **ATS Compatibility Score:** {analysis.ats_compatibility_score} / 100",
        "",
        "## Match Rationale",
        analysis.match_rationale,
        "",
        "## Missing Skills & Keywords",
    ]
    lines.extend([f"- {item}" for item in analysis.missing_skills_and_keywords] or ["- None identified"])

    lines.extend(["", "## Actionable Improvement Suggestions"])
    lines.extend([f"{i}. {item}" for i, item in enumerate(analysis.improvement_suggestions, 1)] or ["- None"])

    lines.extend(["", "## Tailored Professional Summary", analysis.improved_summary, ""])
    return "\n".join(lines)


def on_role_change() -> None:
    selected = st.session_state["selected_role"]
    st.session_state["jd_text"] = ROLE_TEMPLATES.get(selected, "")


if "jd_text" not in st.session_state:
    st.session_state["jd_text"] = ""

st.markdown(
    """
    <div class="app-header">
        <h1 class="app-title">RoleFit Resume Analyzer</h1>
        <p class="app-subtitle">Benchmark a PDF resume against target role requirements—extracting core profile signals, keyword gaps, and tailored positioning.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

left_col, right_col = st.columns([0.95, 1.3], gap="large")

with left_col:
    st.markdown("#### 1. Input")
    uploaded_file = st.file_uploader("Resume PDF", type=["pdf"], label_visibility="collapsed")

    if uploaded_file is not None:
        size_kb = uploaded_file.size / 1024
        st.caption(f"Loaded `{uploaded_file.name}` · `{size_kb:.1f} KB`")

    st.markdown("**Target Role & Job Description**")
    st.selectbox(
        "Search or select a role profile",
        options=list(ROLE_TEMPLATES.keys()),
        key="selected_role",
        on_change=on_role_change,
        help="Click and start typing any field (e.g., Data, Software, Marketing, Finance, HR, Product)",
    )

    job_description = st.text_area(
        "Target Job Description",
        key="jd_text",
        height=175,
        placeholder="Select a role profile above or paste any custom job description here...",
        label_visibility="collapsed",
    )

    run_analysis = st.button("Run Alignment Analysis", type="primary", use_container_width=True)
    show_raw_text = st.checkbox("Inspect extracted PDF text", value=False)

with right_col:
    st.markdown("#### 2. Assessment")

    if run_analysis:
        if uploaded_file is None:
            st.warning("Upload a PDF resume first to run the analysis.")
        elif not job_description.strip():
            st.warning("Select a role profile or paste a job description first.")
        else:
            try:
                with st.spinner("Parsing document and evaluating role alignment..."):
                    resume_text = extract_resume_text(uploaded_file.getvalue())
                    result = analyze_resume(resume_text, job_description)
                st.session_state["analysis_result"] = result
                st.session_state["extracted_resume_text"] = resume_text
            except Exception as exc:
                st.error(f"Could not complete analysis: {exc}")

    if "analysis_result" in st.session_state:
        result: ResumeAnalysis = st.session_state["analysis_result"]
        verdict_label, verdict_class = get_verdict(result.ats_compatibility_score)

        metric_col, rationale_col = st.columns([0.42, 0.58], gap="medium")
        with metric_col:
            st.markdown(
                f"""
                <div class="score-card">
                    <div class="score-label">ATS Alignment Score</div>
                    <div class="score-number">{result.ats_compatibility_score}<span class="muted-copy" style="font-size:1.1rem;">/100</span></div>
                    <div class="verdict-pill {verdict_class}">{verdict_label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with rationale_col:
            st.markdown(
                f"""
                <div class="score-card">
                    <div class="score-label">Evaluator Rationale</div>
                    <div style="font-size:0.92rem;line-height:1.55;">{result.match_rationale}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        tab_gaps, tab_summary, tab_profile = st.tabs(
            ["Gaps & Fixes", "Tailored Summary", "Extracted Profile"]
        )

        with tab_gaps:
            st.markdown("**Missing Skills & Keywords**")
            if result.missing_skills_and_keywords:
                chips_html = "".join(
                    f'<span class="chip-missing">{kw}</span>'
                    for kw in result.missing_skills_and_keywords
                )
                st.markdown(f'<div class="chip-wrap">{chips_html}</div>', unsafe_allow_html=True)
            else:
                st.caption("No missing keywords flagged for this role.")

            st.markdown("**Priority Improvements**")
            for idx, tip in enumerate(result.improvement_suggestions, start=1):
                st.markdown(f"**{idx}.** {tip}")

        with tab_summary:
            st.markdown(
                f'<div class="summary-box">{result.improved_summary}</div>',
                unsafe_allow_html=True,
            )
            st.download_button(
                label="Export Report (.md)",
                data=format_report_markdown(result),
                file_name="rolefit_resume_report.md",
                mime="text/markdown",
            )

        with tab_profile:
            if result.candidate_name:
                st.markdown(f"**Candidate:** {result.candidate_name}")

            st.markdown("**Detected Skills**")
            if result.skills:
                skill_chips = "".join(f'<span class="chip-skill">{s}</span>' for s in result.skills)
                st.markdown(f'<div class="chip-wrap">{skill_chips}</div>', unsafe_allow_html=True)

            if result.experience:
                st.markdown("**Experience**")
                for exp in result.experience:
                    meta = exp.company
                    if exp.duration:
                        meta += f" · {exp.duration}"
                    bullets = "".join(f"<li>{h}</li>" for h in exp.highlights)
                    st.markdown(
                        f"""
                        <div class="entry-card">
                            <div class="entry-title">{exp.role}</div>
                            <div class="entry-meta">{meta}</div>
                            <ul style="margin:0;padding-left:1.15rem;font-size:0.9rem;line-height:1.5;">{bullets}</ul>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

            if result.projects:
                st.markdown("**Projects**")
                for proj in result.projects:
                    tech_line = f'<div class="entry-meta">Stack: {", ".join(proj.technologies)}</div>' if proj.technologies else ""
                    st.markdown(
                        f"""
                        <div class="entry-card">
                            <div class="entry-title">{proj.name}</div>
                            {tech_line}
                            <div style="font-size:0.9rem;line-height:1.5;">{proj.description}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

            if result.education:
                st.markdown("**Education**")
                for edu in result.education:
                    st.markdown(f"- {edu}")

        if show_raw_text and "extracted_resume_text" in st.session_state:
            with st.expander("Raw Extracted Text"):
                st.text(st.session_state["extracted_resume_text"])
    else:
        st.markdown(
            """
            <div class="score-card" style="text-align:center;padding:2.3rem 1.5rem;">
                <div style="font-weight:600;font-size:1rem;margin-bottom:0.35rem;">Ready to evaluate</div>
                <div class="muted-copy">
                    Upload a resume PDF and provide a target job description on the left to generate a structured alignment report.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
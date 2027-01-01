
import os
import io
import json
import zipfile
from pathlib import Path
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv
from groq import Groq


# ---------------- CONFIG ----------------

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

API_KEY = os.getenv("GROQ_API_KEY", "").strip()
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b").strip()

st.set_page_config(
    page_title="DevTeam AI | Engineering Workspace",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------- DESIGN SYSTEM ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --ink: #17233b;
    --muted: #748096;
    --blue: #315efb;
    --line: #e8ebf1;
    --paper: #f7f8fb;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: var(--paper);
    color: var(--ink);
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid var(--line);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.7rem;
}

.brand {
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 8px 5px 25px;
}

.brand-icon {
    background: #17233b;
    color: white;
    border-radius: 12px;
    width: 40px;
    height: 40px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    font-weight: 700;
}

.brand-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 20px;
    font-weight: 700;
    color: #17233b;
}

.brand-sub {
    color: #8993a5;
    font-size: 10px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

.side-label {
    font-size: 10px;
    color: #9aa3b2;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin: 20px 0 10px;
}

.side-item {
    padding: 11px 13px;
    border-radius: 9px;
    color: #647087;
    font-size: 13px;
    margin: 4px 0;
}

.side-item.active {
    color: #315efb;
    background: #eef2ff;
    font-weight: 700;
}

.page-eyebrow {
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    color: #315efb;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.page-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(30px, 4vw, 43px);
    font-weight: 700;
    letter-spacing: -1.8px;
    line-height: 1.12;
    color: #17233b;
    margin: 0;
}

.page-desc {
    color: #788398;
    font-size: 14px;
    margin-top: 12px;
    line-height: 1.7;
    max-width: 650px;
}

.top-status {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    border: 1px solid #dfe8e2;
    background: #f5fbf7;
    color: #32805b;
    padding: 8px 12px;
    border-radius: 7px;
    font-size: 11px;
    font-weight: 700;
}

.section-heading {
    font-family: 'Space Grotesk', sans-serif;
    color: #17233b;
    font-size: 19px;
    font-weight: 700;
    margin: 8px 0 5px;
}

.section-sub {
    color: #8993a5;
    font-size: 12px;
    margin-bottom: 16px;
}

.workspace {
    background: white;
    border: 1px solid #e7eaf0;
    border-radius: 15px;
    padding: 23px;
    margin: 12px 0;
}

.info-panel {
    background: #17233b;
    color: white;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 14px;
}

.info-panel h3 {
    color: white;
    font-size: 18px;
    margin: 0 0 8px;
}

.info-panel p {
    color: #b9c4d8;
    font-size: 12px;
    line-height: 1.7;
}

.agent-card {
    background: white;
    border: 1px solid #e7eaf0;
    border-radius: 12px;
    padding: 15px;
    min-height: 112px;
}

.agent-number {
    color: #315efb;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 12px;
    font-weight: 700;
}

.agent-title {
    font-size: 14px;
    font-weight: 700;
    color: #17233b;
    margin-top: 9px;
}

.agent-desc {
    color: #8791a3;
    font-size: 11px;
    margin-top: 5px;
}

.metric {
    background: white;
    border: 1px solid #e8ebf1;
    border-radius: 10px;
    padding: 15px;
}

.metric-label {
    color: #8490a3;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.metric-value {
    font-family: 'Space Grotesk', sans-serif;
    color: #17233b;
    font-size: 24px;
    font-weight: 700;
    margin-top: 7px;
}

.stButton > button {
    background: #315efb;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 700;
    min-height: 43px;
    padding: 0 20px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #2148d5;
    color: white;
    border: none;
}

.stTextArea textarea, .stTextInput input {
    border: 1px solid #dfe4ed !important;
    border-radius: 9px !important;
    background: #fcfdff !important;
    color: #17233b !important;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    border-bottom: 1px solid #e6eaf1;
}

.stTabs [data-baseweb="tab"] {
    color: #778398;
    font-size: 13px;
    font-weight: 600;
    padding: 12px 15px;
}

.stTabs [aria-selected="true"] {
    color: #315efb !important;
}

.stDownloadButton > button {
    background: white;
    border: 1px solid #dce2eb;
    color: #17233b;
    border-radius: 8px;
    font-weight: 600;
}

.stDownloadButton > button:hover {
    border-color: #315efb;
    color: #315efb;
}

hr {
    border-color: #e9ecf2;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ---------------- AGENT DEFINITIONS ----------------

AGENTS = [
    {
        "name": "Project Planner",
        "role": "Software Architect",
        "description": "Requirement analysis and architecture",
        "number": "01",
    },
    {
        "name": "Python Developer",
        "role": "Backend Developer",
        "description": "Modular Python implementation",
        "number": "02",
    },
    {
        "name": "QA Engineer",
        "role": "Software Tester",
        "description": "Test cases and edge cases",
        "number": "03",
    },
    {
        "name": "Code Reviewer",
        "role": "Senior Developer",
        "description": "Quality review and improvements",
        "number": "04",
    },
]


def ask_agent(client, system_prompt, user_prompt):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.25,
        max_tokens=6000,
    )
    return response.choices[0].message.content or ""


def run_pipeline(requirement, progress):
    client = Groq(api_key=API_KEY)

    results = {}

    progress.progress(10, text="Project Planner is analysing requirements...")

    results["plan"] = ask_agent(
        client,
        """You are a senior software architect.
Analyse the requirement carefully.
Provide:
1. Problem understanding
2. Functional requirements
3. Non-functional requirements
4. Proposed architecture
5. Modules and functions
6. Implementation steps
7. Risks and assumptions
Use clear Markdown.""",
        requirement,
    )

    progress.progress(35, text="Python Developer is generating code...")

    results["code"] = ask_agent(
        client,
        """You are an expert Python backend developer.
Generate complete, modular, executable Python code for the requirement.
Include:
- Proper functions and classes where useful
- Input validation
- Error handling
- Clear comments
- No unnecessary complexity
Return code in Markdown code blocks.
Do not omit important implementation parts.""",
        "Requirement:\n" + requirement + "\n\nImplementation plan:\n" + results["plan"],
    )

    progress.progress(60, text="QA Engineer is preparing test cases...")

    results["tests"] = ask_agent(
        client,
        """You are a professional QA engineer.
Create meaningful test cases for this software.
Include:
1. Unit tests using pytest
2. Normal cases
3. Boundary cases
4. Invalid input cases
5. Expected results
6. Suggested test commands
Provide actual Python test code where possible.""",
        "Requirement:\n" + requirement + "\n\nGenerated code:\n" + results["code"],
    )

    progress.progress(82, text="Code Reviewer is reviewing implementation...")

    results["review"] = ask_agent(
        client,
        """You are a strict senior Python code reviewer.
Review the proposed implementation.
Identify:
1. Bugs
2. Security issues
3. Performance concerns
4. Missing validation
5. Maintainability problems
6. Recommended corrections
7. Overall quality assessment
Be specific. Do not claim that untested code has passed tests.""",
        "Requirement:\n" + requirement
        + "\n\nGenerated code:\n" + results["code"]
        + "\n\nTest cases:\n" + results["tests"],
    )

    progress.progress(100, text="Development workflow completed.")

    results["report"] = f"""# DevTeam AI — Development Report

**Generated:** {datetime.now().strftime("%d %B %Y, %I:%M %p")}

## Project Requirement
{requirement}

## 1. Project Plan
{results['plan']}

## 2. Python Implementation
{results['code']}

## 3. QA Test Cases
{results['tests']}

## 4. Code Review
{results['review']}

## Final Note
This report was generated by an AI-assisted development workflow.
Generated code and tests should be executed and verified before production use.
"""

    return results


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("""
    <div class="brand">
        <div class="brand-icon">D</div>
        <div>
            <div class="brand-name">DevTeam AI</div>
            <div class="brand-sub">Engineering workspace</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="side-label">WORKSPACE</div>', unsafe_allow_html=True)
    st.markdown('<div class="side-item active">▦ &nbsp; Project Studio</div>', unsafe_allow_html=True)
    st.markdown('<div class="side-item">⌘ &nbsp; Agent Workflow</div>', unsafe_allow_html=True)
    st.markdown('<div class="side-item">▤ &nbsp; Documentation</div>', unsafe_allow_html=True)

    st.markdown('<div class="side-label">SYSTEM</div>', unsafe_allow_html=True)
    st.markdown('<div class="side-item">⚙ &nbsp; Configuration</div>', unsafe_allow_html=True)

    st.divider()

    st.markdown("**AI ENGINE**")
    st.caption(f"Model: {MODEL}")
    st.caption("API credentials: Server-side")


# ---------------- MAIN HEADER ----------------

st.markdown('<div class="page-eyebrow">AI SOFTWARE ENGINEERING PLATFORM</div>', unsafe_allow_html=True)

left, right = st.columns([4, 1])

with left:
    st.markdown(
        '<div class="page-title">Build software.<br>With an intelligent team.</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="page-desc">Turn your software requirements into an implementation plan, '
        'Python code, test cases and a professional code review — using four specialised AI agents.</div>',
        unsafe_allow_html=True,
    )

with right:
    st.markdown(
        '<div style="text-align:right;padding-top:10px">'
        '<span class="top-status">● SYSTEM READY</span></div>',
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)


# ---------------- AGENT OVERVIEW ----------------

st.markdown('<div class="section-heading">Your development team</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Four specialised agents. One connected workflow.</div>', unsafe_allow_html=True)

agent_cols = st.columns(4)

for col, agent in zip(agent_cols, AGENTS):
    with col:
        st.markdown(f"""
        <div class="agent-card">
            <div class="agent-number">AGENT {agent['number']}</div>
            <div class="agent-title">{agent['name']}</div>
            <div class="agent-desc">{agent['role']} · {agent['description']}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)


# ---------------- WORKSPACE ----------------

main_col, info_col = st.columns([2.15, 1], gap="large")

with main_col:
    st.markdown('<div class="section-heading">Project requirements</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub">Describe what you want your software to do.</div>',
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        project_name = st.text_input(
            "PROJECT NAME",
            placeholder="e.g. Student Management System",
        )

        requirement = st.text_area(
            "SOFTWARE REQUIREMENT",
            height=220,
            placeholder=(
                "Example:\n\n"
                "Build a student management system in Python.\n"
                "It should allow an admin to add students, update records, "
                "search students and display student information.\n"
                "Use proper validation and error handling."
            ),
        )

        run_button = st.button(
            "Generate development workflow  →",
            type="primary",
            use_container_width=True,
        )

with info_col:
    st.markdown("""
    <div class="info-panel">
        <div style="font-size:10px;letter-spacing:2px;color:#91a9ff;font-weight:800">
            HOW IT WORKS
        </div>
        <h3>From idea to implementation.</h3>
        <p>Your requirement moves through four dedicated AI roles. Each agent builds on the previous agent's output.</p>
        <hr style="border-color:#34425b">
        <p><b>01 — PLAN</b><br>Understand and structure the project.</p>
        <p><b>02 — DEVELOP</b><br>Generate modular Python code.</p>
        <p><b>03 — TEST</b><br>Prepare test cases and edge cases.</p>
        <p><b>04 — REVIEW</b><br>Inspect code quality and risks.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="metric">
        <div class="metric-label">WORKFLOW TYPE</div>
        <div class="metric-value" style="font-size:19px">Sequential AI</div>
        <div style="color:#8993a5;font-size:11px;margin-top:5px">
            Four connected development agents
        </div>
    </div>
    """, unsafe_allow_html=True)


# ---------------- EXECUTION ----------------

if run_button:
    if not API_KEY:
        st.error(
            "Backend API key not found. Check that GROQ_API_KEY is saved "
            "in the .env file beside app.py."
        )
    elif not requirement.strip():
        st.warning("Please enter your software requirement first.")
    else:
        st.session_state.pop("results", None)

        st.markdown("---")
        st.markdown('<div class="section-heading">Workflow execution</div>', unsafe_allow_html=True)

        progress = st.progress(0, text="Preparing development team...")

        try:
            results = run_pipeline(requirement.strip(), progress)
            st.session_state["results"] = results
            st.session_state["project_name"] = project_name.strip() or "Untitled Project"
            st.success("All four agents have completed their tasks.")

        except Exception as error:
            progress.empty()
            st.error(f"Workflow error: {error}")
            st.info(
                "Check your Groq API key, model access and internet connection. "
                "The workflow may need to be run again."
            )


# ---------------- RESULTS ----------------

if st.session_state.get("results"):
    results = st.session_state["results"]
    name = st.session_state.get("project_name", "Untitled Project")

    st.markdown("---")
    st.markdown('<div class="page-eyebrow">PROJECT OUTPUT</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-heading">{name}</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub">Your AI team has prepared the following deliverables.</div>',
        unsafe_allow_html=True,
    )

    tabs = st.tabs([
        "01 · Plan",
        "02 · Python Code",
        "03 · QA Tests",
        "04 · Code Review",
        "05 · Final Report",
    ])

    keys = ["plan", "code", "tests", "review", "report"]

    for tab, key in zip(tabs, keys):
        with tab:
            st.markdown(results[key])

            extension = "py" if key == "code" else "md"
            filename = f"{key}.{extension}"

            st.download_button(
                f"Download {key.title()}",
                data=results[key],
                file_name=filename,
                mime="text/plain",
                key=f"download_{key}",
            )

    st.markdown("<br>", unsafe_allow_html=True)

    all_files = {
        "project_plan.md": results["plan"],
        "main.py": results["code"],
        "test_cases.md": results["tests"],
        "code_review.md": results["review"],
        "development_report.md": results["report"],
    }

    zip_buffer = io.BytesIO()

    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for filename, content in all_files.items():
            archive.writestr(filename, content)

    st.download_button(
        "Download complete project deliverables (.zip)",
        data=zip_buffer.getvalue(),
        file_name="DevTeam_AI_Deliverables.zip",
        mime="application/zip",
        type="primary",
    )

st.markdown("---")
st.markdown(
    '<div style="text-align:center;color:#9aa3b2;font-size:11px">'
    'DEVTEAM AI · AI-POWERED SOFTWARE ENGINEERING WORKSPACE'
    '</div>',
    unsafe_allow_html=True,
)

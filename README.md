# DevTeam AI — Multi-Agent Software Engineering Assistant

<p align="center"><strong>Turn a software requirement into a structured development package.</strong></p>
<p align="center">![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) ![Groq](https://img.shields.io/badge/LLM-Groq-F55036) ![Agents](https://img.shields.io/badge/Architecture-Multi--Agent-7C3AED)</p>

## Overview
DevTeam AI is a Streamlit-based software-engineering assistant. Four specialised AI roles organise a requirement, draft implementation code, prepare test cases and review the generated output.

## Agent workflow
1. **Project Planner** — analyses the requirement and proposes an implementation plan.
2. **Python Developer** — drafts modular Python code.
3. **QA Engineer** — prepares test scenarios and edge cases.
4. **Code Reviewer** — checks generated output and suggests improvements.

## Features
- Requirement analysis and planning
- Python code generation
- QA test-case preparation
- AI-assisted code review
- Organised results and downloadable deliverables

## Setup
```powershell
git clone https://github.com/sariya2007/DevTeam-AI.git
cd DevTeam-AI
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
Set `GROQ_API_KEY` in local `.env`, then run:
```bash
streamlit run app.py
```

## Security & responsible use
Keep the API key on the backend, never in frontend code or Git. AI-generated code and tests are drafts: inspect, run and validate them before use.

## Repository
[Open DevTeam AI](https://github.com/sariya2007/DevTeam-AI)

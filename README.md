# DevTeam AI — Multi-Agent Software Engineering Platform

<p align="center">
  <strong>Transform Software Requirements into Structured Development Deliverables with AI</strong>
</p>

<p align="center">
  Python · Streamlit · Groq API · Multi-Agent AI
</p>

---

## Overview

**DevTeam AI** is an AI-powered multi-agent software engineering platform designed to automate key stages of the software development lifecycle.

Instead of relying on a single AI assistant, the platform uses four specialised AI agents that collaborate sequentially to transform a software requirement into a structured development package.

From requirement analysis and Python code generation to test case creation and code review, DevTeam AI brings essential software engineering tasks together in one workspace.

## Project Objectives

The main objective of this project is to demonstrate how specialised AI agents can collaborate to simplify and automate software development workflows.

The system aims to:

- Analyse software requirements.
- Create structured implementation plans.
- Generate modular Python code.
- Prepare unit tests and edge-case scenarios.
- Review generated code for potential issues.
- Produce a consolidated development report.

## AI Agent Architecture

DevTeam AI consists of four specialised agents.

### 01 — Project Planner

**Role:** Software Architect

Responsibilities:

- Understand and analyse software requirements.
- Identify functional and non-functional requirements.
- Design the proposed software architecture.
- Identify modules and functions.
- Prepare an implementation roadmap.
- Highlight assumptions and potential risks.

### 02 — Python Developer

**Role:** Backend Developer

Responsibilities:

- Generate Python implementation code.
- Organise code into logical functions and modules.
- Include input validation.
- Implement error handling.
- Follow clean coding practices.

### 03 — QA Engineer

**Role:** Software Tester

Responsibilities:

- Generate unit test cases.
- Identify normal and boundary scenarios.
- Prepare invalid-input test cases.
- Suggest expected test results.
- Generate pytest-based testing examples.

### 04 — Code Reviewer

**Role:** Senior Developer

Responsibilities:

- Review generated Python code.
- Identify potential bugs.
- Highlight security concerns.
- Evaluate code quality and maintainability.
- Recommend improvements and corrections.

## Workflow

The platform follows a sequential multi-agent workflow.

```text
          SOFTWARE REQUIREMENT
                   |
                   v
          PROJECT PLANNER
                   |
                   v
          PYTHON DEVELOPER
                   |
                   v
             QA ENGINEER
                   |
                   v
            CODE REVIEWER
                   |
                   v
          FINAL DEVELOPMENT
                REPORT
```

Each agent receives the relevant output from previous stages to provide context for its task.

## Key Features

- **Multi-Agent Collaboration:** Four specialised AI agents work together.
- **Requirement Analysis:** Converts user requirements into a structured development plan.
- **Python Code Generation:** Generates Python implementation code.
- **Automated Test Preparation:** Creates unit tests and edge-case scenarios.
- **AI Code Review:** Identifies potential issues and suggests improvements.
- **Organised Results:** Separate sections for plans, code, tests, reviews and reports.
- **Downloadable Deliverables:** Download individual outputs or a complete ZIP package.
- **Interactive Dashboard:** A clean workspace built with Streamlit.
- **Backend API Security:** API credentials are stored in environment variables rather than frontend code.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Groq API | AI model integration |
| python-dotenv | Environment variable management |
| pytest | Generated testing examples |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
DevTeam-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
└── .env
```

**Note:** `.env` is a local configuration file and must not be uploaded to GitHub.

## Installation and Setup

### Prerequisites

Make sure you have:

- Python 3.10 or newer.
- Git installed.
- A Groq API key.
- Internet connectivity.

### 1. Clone the Repository

```bash
git clone https://github.com/sariya2007/DevTeam-AI.git
```

### 2. Open the Project Folder

```bash
cd DevTeam-AI
```

### 3. Create a Virtual Environment

Windows:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the same directory as `app.py`.

Add:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key.

Never publish your actual API key or commit your `.env` file.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local application:

```text
http://localhost:8501
```

## How to Use

1. Launch the DevTeam AI application.
2. Enter a project name.
3. Describe your software requirement in the requirement editor.
4. Select **Generate development workflow**.
5. Allow the four AI agents to process the requirement.
6. Explore the generated outputs in the result tabs.
7. Download individual deliverables or the complete ZIP package.

## Expected Deliverables

After completing the workflow, the platform generates:

| Deliverable | Description |
|---|---|
| Project Plan | Requirement analysis and implementation strategy |
| Python Code | AI-generated Python implementation |
| QA Test Cases | Unit tests and edge-case scenarios |
| Code Review | Potential issues and improvement recommendations |
| Development Report | Consolidated project documentation |

## Security Considerations

Security is an important part of the project configuration.

- API credentials are read from backend environment variables.
- API keys are not intended to be exposed in browser-side code.
- `.env` is excluded through `.gitignore`.
- Users should keep their API credentials private.
- Generated code should be reviewed and tested before production deployment.

## Limitations

- AI-generated code may contain bugs or incomplete implementations.
- Generated tests are examples and must be executed to verify actual behaviour.
- Code review recommendations require developer validation.
- Workflow execution depends on API availability, model access and internet connectivity.
- Large requirements may require additional refinement.

## Future Enhancements

Potential improvements include:

- Support for additional programming languages.
- Automated execution of generated unit tests.
- Integration with GitHub repositories.
- Persistent project history and version tracking.
- More advanced debugging and code correction agents.
- Visual software architecture diagrams.
- Exportable project documentation in PDF format.

## Project Information

**Project Name:** DevTeam AI

**Project Category:** Artificial Intelligence / Agentic AI / Software Engineering Automation

**Primary Language:** Python

**Interface:** Streamlit

**AI Integration:** Groq API

**Developer:** Saria Maimoona

**GitHub Repository:**  
https://github.com/sariya2007/DevTeam-AI

---

<p align="center">
  <strong>DevTeam AI</strong>
  <br>
  Intelligent Agents. Structured Development. Better Workflows.
</p>

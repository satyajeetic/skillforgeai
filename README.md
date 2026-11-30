# 🚀 SKILLFORGE AI

### From Workforce Skills to Future Ready Teams

**Turning workforce intelligence into smarter project decisions.**

SKILLFORGE AI is an intelligent workforce planning prototype that helps organizations understand employee capabilities, identify skill gaps, evaluate project readiness, and recommend focused learning opportunities.

<p align="center">
  <strong>🎯 Skill Intelligence | 📊 Project Readiness | 🧠 Learning Recommendations | 👥 Team Insights</strong>
</p>

---
## Problem

Employee skills are often scattered across spreadsheets, resumes, training records, and project histories. Project requirements also change over time. This makes it difficult for project managers and learning teams to see capability gaps early and plan development activities.

## Proposed solution

SKILLFORGE AI brings the workflow into one place:

1. Load employee skill profiles.
2. Define project skill requirements.
3. Compare current proficiency with required proficiency.
4. Review skill gaps and a transparent readiness indicator.
5. Explore team skill coverage.
6. Review suggested learning actions.

## Current prototype scope

This repository contains a **starter MVP** with:
- A Streamlit dashboard.
- Sample fictional employee and project datasets.
- Skill-gap and readiness calculations.
- A simple team-coverage view.
- Rule-based learning suggestions.

The current starter version does **not** claim validated prediction of employee performance, live HR-system integration, or a completed Gemini integration. Those are potential extensions.

## Technology stack

- Python
- Streamlit
- Pandas
- Plotly

## Project structure

```text
skillforge-ai/
├── app.py
├── requirements.txt
├── .gitignore
├── .env.example
├── README.md
├── data/
│   ├── employees.csv
│   ├── employee_skills.csv
│   └── project_requirements.csv
└── modules/
    ├── __init__.py
    ├── skill_gap.py
    └── recommendations.py
```

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/skillforge-ai.git
cd skillforge-ai
```

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
streamlit run app.py
```

The app will open in your browser, usually at `http://localhost:8501`.

## Data format

- `employees.csv`: employee ID, name, department, and experience.
- `employee_skills.csv`: employee ID, skill, and proficiency level from 1 to 5.
- `project_requirements.csv`: project name, required skill, and required proficiency level from 1 to 5.

Use fictional or properly consented data. Do not commit confidential employee information, API keys, passwords, or private company records.

## Team SKILLFORGE AI

| Member | Registration number | Department / year | Responsibility |
|---|---|---|---|
| Satyajeet Nayak | 2401020821 | CSE (AIML), 3rd Year | Team Lead |
| Kashish Pradhan | 2401020096 | CSE, 3rd Year | Frontend / UX |
| Susovon Patra | 2401020503 | CSE (AIDS), 3rd Year | Backend / Integration |
| Nihar Ranjan Dora | 2401020424 | CSE (AIDS), 3rd Year | AI / Prompt Engineering |
| Prajakta Sahoo | 2401020860 | CSE, 3rd Year | Testing / Presentation |

**Team Lead contact:** Satyajeet.nayak.2006@gmail.com

## Responsible use

SKILLFORGE AI is intended as decision support for workforce development and project planning. Skill scores may be incomplete or self-reported. Recommendations should be reviewed by people, and the system should not make automated hiring, promotion, or termination decisions.

## Roadmap

- [ ] Employee and project data upload
- [ ] Skill-gap analysis
- [ ] Project readiness dashboard
- [ ] Team composition optimization
- [ ] AI-assisted learning recommendations
- [ ] Exportable reports
- [ ] Authentication and role-based access
- [ ] Evaluation using validated test data

## Project status

Hackathon prototype / starter MVP. Update this section as features are implemented and tested.

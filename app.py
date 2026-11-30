from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

from modules.skill_gap import calculate_skill_gaps, project_readiness, employee_skill_coverage
from modules.recommendations import learning_suggestion

st.set_page_config(page_title="SKILLFORGE AI", page_icon="🧠", layout="wide")

ROOT = Path(__file__).parent
DATA = ROOT / "data"

st.title("🧠 SKILLFORGE AI")
st.caption("From workforce skills to future-ready teams.")
st.write(
    "Compare employee capabilities with project requirements, identify skill gaps, "
    "and explore development actions using transparent calculations."
)

@st.cache_data
def load_data():
    employees = pd.read_csv(DATA / "employees.csv")
    skills = pd.read_csv(DATA / "employee_skills.csv")
    requirements = pd.read_csv(DATA / "project_requirements.csv")
    return employees, skills, requirements

employees, skills, requirements = load_data()

project_names = sorted(requirements["project"].dropna().unique().tolist())
selected_project = st.selectbox("Select a project", project_names)
project_req = requirements[requirements["project"] == selected_project].copy()

st.sidebar.header("Data")
st.sidebar.info("This starter MVP uses fictional sample records stored in the data/ folder.")
st.sidebar.markdown("**Proficiency scale**")
st.sidebar.write("1 = Beginner · 2 = Basic · 3 = Intermediate · 4 = Advanced · 5 = Expert")

readiness = project_readiness(skills, project_req)
k1, k2, k3 = st.columns(3)
k1.metric("Employee profiles", employees["employee_id"].nunique())
k2.metric("Required skills", project_req["skill"].nunique())
k3.metric("Overall skill-pool coverage", f"{readiness}%")

st.subheader("Project skill requirements")
st.dataframe(project_req[["skill", "required_level"]], use_container_width=True, hide_index=True)

st.subheader("Skill gap analysis")
gaps = calculate_skill_gaps(skills, project_req)
display_cols = ["project", "skill", "required_level", "employee_id", "level", "gap", "coverage"]
st.dataframe(gaps[display_cols], use_container_width=True, hide_index=True)

chart_data = (
    gaps.groupby("skill", as_index=False)
    .agg(best_available_level=("level", "max"), required_level=("required_level", "max"))
)
chart_data["best_available_level"] = chart_data["best_available_level"].fillna(0)
chart_data = chart_data.melt(
    id_vars="skill",
    value_vars=["best_available_level", "required_level"],
    var_name="measure",
    value_name="proficiency"
)
fig = px.bar(
    chart_data, x="skill", y="proficiency", color="measure", barmode="group",
    title="Best available proficiency vs project target",
    labels={"skill": "Skill", "proficiency": "Level (1–5)", "measure": "Measure"}
)
fig.update_yaxes(range=[0, 5])
st.plotly_chart(fig, use_container_width=True)

st.subheader("Employee coverage")
coverage = employee_skill_coverage(skills, project_req)
coverage = coverage.merge(employees[["employee_id", "name", "department"]], on="employee_id", how="left")
st.dataframe(coverage[["employee_id", "name", "department", "coverage_percent"]],
             use_container_width=True, hide_index=True)

st.subheader("Suggested learning actions")
suggestions = []
for _, row in project_req.iterrows():
    skill = row["skill"]
    best = float(skills.loc[skills["skill"] == skill, "level"].max()) if (skills["skill"] == skill).any() else 0
    suggestions.append({
        "skill": skill,
        "best_available_level": best,
        "required_level": float(row["required_level"]),
        "suggestion": learning_suggestion(skill, best, float(row["required_level"]))
    })
st.dataframe(pd.DataFrame(suggestions), use_container_width=True, hide_index=True)

st.divider()
st.caption(
    "Prototype note: readiness is a rules-based skill-coverage indicator, not a prediction "
    "of employee performance. Use synthetic or consented data and keep staffing decisions under human review."
)

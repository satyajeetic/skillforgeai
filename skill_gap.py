import pandas as pd


def calculate_skill_gaps(employee_skills: pd.DataFrame,
                          project_requirements: pd.DataFrame) -> pd.DataFrame:
    """Compare each employee's proficiency with each project skill requirement."""
    required_cols = {"project", "skill", "required_level"}
    employee_cols = {"employee_id", "skill", "level"}

    if not required_cols.issubset(project_requirements.columns):
        raise ValueError(f"Project requirements must contain: {sorted(required_cols)}")
    if not employee_cols.issubset(employee_skills.columns):
        raise ValueError(f"Employee skills must contain: {sorted(employee_cols)}")

    merged = project_requirements.merge(
        employee_skills,
        on="skill",
        how="left"
    )
    merged["level"] = merged["level"].fillna(0).astype(float)
    merged["gap"] = (merged["required_level"] - merged["level"]).clip(lower=0)
    merged["coverage"] = (
        merged["level"] / merged["required_level"].replace(0, pd.NA)
    ).fillna(0).clip(upper=1)
    return merged


def project_readiness(employee_skills: pd.DataFrame,
                      project_requirements: pd.DataFrame) -> float:
    """Return average skill coverage as a percentage for the available skill pool."""
    if project_requirements.empty:
        return 0.0

    available = (
        employee_skills.groupby("skill")["level"].max().rename("best_level")
    )
    view = project_requirements.join(
        available, on="skill"
    )
    view["best_level"] = view["best_level"].fillna(0)
    required = view["required_level"].replace(0, pd.NA)
    coverage = (view["best_level"] / required).fillna(0).clip(upper=1)
    return round(float(coverage.mean() * 100), 1)


def employee_skill_coverage(employee_skills: pd.DataFrame,
                            project_requirements: pd.DataFrame) -> pd.DataFrame:
    """Calculate the proportion of project skill requirements covered by each employee."""
    rows = []
    required = project_requirements.set_index("skill")["required_level"].to_dict()

    for employee_id, group in employee_skills.groupby("employee_id"):
        levels = group.set_index("skill")["level"].to_dict()
        scores = []
        for skill, target in required.items():
            current = float(levels.get(skill, 0))
            scores.append(min(current / float(target), 1.0) if target else 0.0)
        rows.append({
            "employee_id": employee_id,
            "coverage_percent": round(sum(scores) / len(scores) * 100, 1) if scores else 0.0
        })

    return pd.DataFrame(rows).sort_values("coverage_percent", ascending=False)

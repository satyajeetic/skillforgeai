def learning_suggestion(skill: str, current_level: float, required_level: float) -> str:
    """Return a simple, explainable learning suggestion for a skill shortfall."""
    gap = max(0, required_level - current_level)
    if gap == 0:
        return f"{skill}: requirement met; maintain proficiency through practical work."
    if gap <= 1:
        return f"{skill}: complete a focused refresher and one practical exercise."
    if gap <= 2:
        return f"{skill}: follow a structured beginner-to-intermediate learning path and build a small project."
    return f"{skill}: start with fundamentals, complete guided training, then validate with a supervised project."

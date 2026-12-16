
WEIGHTS = {
    "skill_fit": 0.30,
    "availability": 0.15,
    "workload_headroom": 0.15,
    "interest": 0.10,
    "experience": 0.10,
    "continuity": 0.08,
    "verified_performance": 0.07,
    "career_growth": 0.05,
}


def calculate_match(employee):
    """
    Calculate an explainable employee-project
    compatibility score.

    All factor values must be between 0 and 100.
    """

    # Hard eligibility checks are separate
    if not employee.get("eligible", False):
        return {
            "eligible": False,
            "score": 0,
            "explanation": "Employee does not meet mandatory requirements."
        }

    score = sum(
        employee.get(factor, 0) * weight
        for factor, weight in WEIGHTS.items()
    )

    breakdown = {
        factor: employee.get(factor, 0) * weight
        for factor, weight in WEIGHTS.items()
    }

    return {
        "eligible": True,
        "score": round(score, 2),
        "breakdown": breakdown,
        "explanation": (
            "Score calculated using eight weighted "
            "workforce matching factors."
        )
    }


if __name__ == "__main__":

    sample_employee = {
        "eligible": True,
        "skill_fit": 95,
        "availability": 90,
        "workload_headroom": 80,
        "interest": 85,
        "experience": 90,
        "continuity": 75,
        "verified_performance": 88,
        "career_growth": 95,
    }

    result = calculate_match(sample_employee)

    print("SkillSphere AI - Adaptive Match")
    print("--------------------------------")
    print("Eligible:", result["eligible"])
    print("Matching Score:", result["score"], "/ 100")
    print("Explanation:", result["explanation"])

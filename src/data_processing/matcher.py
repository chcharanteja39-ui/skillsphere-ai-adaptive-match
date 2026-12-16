
import pandas as pd

from src.matching_engine.scoring import calculate_match


SKILL_MAPPING = {
    "python": "python_required",
    "sql": "sql_required",
    "machine_learning": "machine_learning_required",
    "java": "java_required",
    "cloud": "cloud_required",
    "cybersecurity": "cybersecurity_required",
}


def calculate_skill_fit(employee, project):
    """
    Calculate skill compatibility from 0 to 100.
    Only skills required by the project are considered.
    """

    weighted_score = 0
    total_weight = 0

    for employee_skill, project_requirement in SKILL_MAPPING.items():

        required = project[project_requirement]

        if required <= 0:
            continue

        employee_level = employee[employee_skill]

        coverage = min(employee_level / required, 1.0)

        weighted_score += coverage * required
        total_weight += required

    if total_weight == 0:
        return 0

    return round((weighted_score / total_weight) * 100, 2)


def check_eligibility(employee, project):
    """
    Apply mandatory project eligibility rules.
    These are separate from the matching score.
    """

    checks = {
        "availability": (
            employee["availability"] >= project["min_availability"]
        ),
        "workload": (
            employee["workload_headroom"]
            >= project["min_workload_headroom"]
        ),
        "experience": (
            employee["experience"] >= project["min_experience"]
        ),
    }

    return all(checks.values()), checks


def match_employee_to_project(employee, project):

    eligible, checks = check_eligibility(employee, project)

    skill_fit = calculate_skill_fit(employee, project)

    profile = {
        "eligible": eligible,
        "skill_fit": skill_fit,
        "availability": employee["availability"],
        "workload_headroom": employee["workload_headroom"],
        "interest": employee["interest"],
        "experience": employee["experience"],
        "continuity": employee["continuity"],
        "verified_performance": employee["verified_performance"],
        "career_growth": employee["career_growth"],
    }

    result = calculate_match(profile)

    result["employee_id"] = employee["employee_id"]
    result["project_id"] = project["project_id"]
    result["skill_fit"] = skill_fit
    result["eligibility_checks"] = checks

    return result


def rank_employees_for_project(employees, project):

    results = []

    for _, employee in employees.iterrows():

        result = match_employee_to_project(employee, project)

        results.append(result)

    return sorted(
        results,
        key=lambda item: item["score"],
        reverse=True
    )

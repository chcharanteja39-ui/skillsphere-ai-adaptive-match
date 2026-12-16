
from pathlib import Path
import pandas as pd

from src.data_processing.matcher import rank_employees_for_project


# Locate the project root directory
ROOT = Path(__file__).resolve().parent.parent

EMPLOYEE_FILE = ROOT / "data" / "raw" / "employees.csv"
PROJECT_FILE = ROOT / "data" / "raw" / "projects.csv"


def load_datasets():
    """Load employee and project datasets."""

    employees = pd.read_csv(EMPLOYEE_FILE)
    projects = pd.read_csv(PROJECT_FILE)

    return employees, projects


def display_project_results(project, results):

    print("\n" + "=" * 65)
    print(f"PROJECT: {project['project_name']}")
    print(f"PROJECT ID: {project['project_id']}")
    print("=" * 65)

    eligible_results = [
        result for result in results
        if result["eligible"]
    ]

    if not eligible_results:
        print("No eligible employees found.")
    else:
        print("\nRECOMMENDED EMPLOYEES\n")

        for rank, result in enumerate(
            eligible_results, start=1
        ):
            print(f"Rank: {rank}")
            print(f"Employee: {result['employee_id']}")
            print(f"Matching Score: {result['score']}/100")
            print(f"Skill Fit: {result['skill_fit']}%")

            print("Score Breakdown:")

            for factor, value in result["breakdown"].items():
                print(f"  {factor}: {round(value, 2)}")

            print("-" * 40)

    ineligible_results = [
        result for result in results
        if not result["eligible"]
    ]

    if ineligible_results:
        print("\nINELIGIBLE EMPLOYEES")

        for result in ineligible_results:
            failed_checks = [
                name for name, passed
                in result["eligibility_checks"].items()
                if not passed
            ]

            print(
                f"{result['employee_id']}: "
                f"Failed {', '.join(failed_checks)}"
            )


def main():

    print("\nSKILLSPHERE AI - ADAPTIVE MATCH")
    print("Enterprise Workforce Intelligence")
    print("=" * 65)

    employees, projects = load_datasets()

    print(f"Employees loaded: {len(employees)}")
    print(f"Projects loaded: {len(projects)}")

    for _, project in projects.iterrows():

        results = rank_employees_for_project(
            employees,
            project
        )

        display_project_results(project, results)

    print("\nMatching analysis completed successfully.")


if __name__ == "__main__":
    main()

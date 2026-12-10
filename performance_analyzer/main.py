
from performance_analyzer.validator import (
    validate_score,
    compute_grade
)

from performance_analyzer.metrics import analyze_class


def main():
    records = [
        {"score": 92.5, "valid": True},
        {"score": 85.0, "valid": True},
        {"score": 35.0, "valid": True},
        {"score": 120.0, "valid": False},
        {"score": 65.0, "valid": True}
    ]

    print("===== PERFORMANCE ANALYSER =====")

    for record in records:
        is_valid, score = validate_score(record["score"])

        if is_valid:
            grade, points = compute_grade(score)
            print(
                f"Score: {score} | Grade: {grade} "
                f"| Points: {points}"
            )

    average, pass_percentage = analyze_class(records)

    print("\n===== CLASS REPORT =====")
    print("Average:", average)
    print("Pass Percentage:", pass_percentage)


if __name__ == "__main__":
    main()

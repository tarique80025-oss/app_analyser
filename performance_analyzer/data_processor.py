
import csv

from performance_analyzer.validator import validate_score


def load_students(filename):
    students = []

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            is_valid, score = validate_score(row["score"])

            students.append({
                "name": row["name"],
                "score": score,
                "valid": is_valid
            })

    return students

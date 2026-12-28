from typing import Dict, Optional, Union

from Student_info import student_info


def get_grade(percentage: float) -> str:
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    return "Fail"


def calculate_results() -> Optional[Dict[str, Union[int, float, str]]]:
    student = student_info()
    if student is None:
        print("Calculation cancelled because no valid student was loaded.")
        return None

    marks = student["marks"]
    total = sum(marks.values())
    average = total / len(marks) if marks else 0
    percentage = total / 500 * 100
    grade = get_grade(percentage)

    print("\n--- Student Result Summary ---")
    print(f"Name       : {student['name']}")
    print(f"Total      : {total} / 500")
    print(f"Average    : {average:.2f}")
    print(f"Percentage : {percentage:.2f}%")
    print(f"Grade      : {grade}")

    return {
        "total": total,
        "average": average,
        "percentage": percentage,
        "grade": grade,
    }


if __name__ == "__main__":
    calculate_results()

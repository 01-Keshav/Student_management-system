from Student_info import student_info


def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    else:
        return "Fail"


def calculate_results():
    # Fetch the matched student dictionary from student_data.py
    student = student_info()

    if student is None:
        print("Calculation cancelled because no valid student was loaded.")
        return None

    name = student["name"]
    marks = student["marks"]

    max_total = 500
    total = sum(marks.values())
    average = total / len(marks)
    percentage = (total / max_total) * 100
    grade = get_grade(percentage)

    print("\n--- Student Result Summary ---")
    print(f"Name       : {name}")
    print(f"Total      : {total} / {max_total}")
    print(f"Average    : {average:.2f}")
    print(f"Percentage : {percentage:.2f}%")
    print(f"Grade      : {grade}")

    return {
        "name": name,
        "total": total,
        "average": average,
        "percentage": percentage,
        "grade": grade,
    }


if __name__ == "__main__":
    calculate_results()

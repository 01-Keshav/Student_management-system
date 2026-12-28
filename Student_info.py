import json


def student_info():
    try:
        with open("student.json", "r", encoding="utf-8") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        print("Unable to read student.json.")
        return None

    try:
        student_name = input("Enter your name: ").strip().upper()
        student_roll = input("Enter your RollNo: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled.")
        return None

    if student_roll in data and data[student_roll]["name"] == student_name:
        return data[student_roll]

    print("Student not found.")
    return None


def display_student_table():
    try:
        with open("student.json", "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print("student.json file not found!")
        return

    print("\n" + "=" * 90)
    print(
        f"{'Roll No':<10} {'Name':<25} {'Data_Structure':<16} {'Operating_System':<18} {'IT':<8} {'Math':<8} {'C':<8}"
    )
    print("=" * 90)

    for roll_no, student in data.items():
        marks = student["marks"]
        print(
            f"{roll_no:<10} {student['name']:<25} "
            f"{marks['Data_Structure']:<16} {marks['Operating_System']:<18} "
            f"{marks['Information_Technology']:<8} {marks['Math']:<8} {marks['C']:<8}"
        )

    print("=" * 90)


if __name__ == "__main__":
    student_info()
    display_student_table()

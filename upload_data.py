import json


def update_data():
    rollno = input("Enter student RollNo: ").strip()
    name = input("Enter student name: ").upper()

    subject = [
        "Data_Structure",
        "Operating_System",
        "Information_Technology",
        "Math",
        "C",
    ]
    marks = {}
    for sub in subject:
        score = int(input(f"Enter marks for {sub}:"))
        marks[sub] = score

    with open("student.json", "r", encoding="utf-8") as data_file:
        data = json.load(data_file)

    data[rollno] = {"name": name, "marks": marks}
    with open("student.json", "w", encoding="utf-8") as data_file:
        json.dump(data, data_file, indent=4)


if __name__ == "__main__":
    update_data()

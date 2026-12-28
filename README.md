<div align="center">
  <img src="assets/student-management-banner.svg" alt="Lavender 3D Student Management System banner" width="100%">
  <p><strong>A lightweight Python CLI for student records, marks, and grades.</strong></p>
  <p>
    <img src="https://img.shields.io/badge/Python-3.8%2B-80639A?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.8 or newer">
    <img src="https://img.shields.io/badge/Dependencies-Standard%20Library-9B7BB5?style=for-the-badge" alt="Standard library only">
    <img src="https://img.shields.io/badge/Storage-JSON-B69ACB?style=for-the-badge" alt="JSON storage">
  </p>
</div>

---

## Overview

The **Student Management System** is an interactive terminal application backed by a local `student.json` file. It looks up students by name and roll number, calculates results, displays records in a formatted table, and adds student records. It uses only the Python standard library.

## Features

- Search for a student using an exact roll number and a case-insensitive name match.
- Calculate total marks, subject average, percentage, and letter grade.
- View student marks in fixed-width terminal tables.
- Add a student record to the local JSON dataset.
- Run the result calculator independently with `python calculation.py`.
- Use the application without third-party packages.

## Project Structure

```text
Student_management-system/
├── assets/
│   └── student-management-banner.svg  # Lavender 3D-style README banner
├── main.py                             # CLI entry point and menu
├── Student_info.py                    # Student lookup and table display
├── calculation.py                     # Result and grade calculations
├── upload_data.py                     # Add student records
├── student.json                       # Local student dataset
├── requirements.txt                   # Notes that no external packages are needed
└── README.md
```

## Requirements and Setup

### Requirements

- Python 3.8 or newer
- No third-party packages

### Create a virtual environment (optional)

Run commands from the project root because the application reads `student.json` relative to the current working directory.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Usage

Start the interactive application from the project root:

```console
python main.py
```

To calculate a result without opening the menu:

```console
python calculation.py
```

### Menu

| Option | Label | Action | Underlying Function |
| :--- | :--- | :--- | :--- |
| `1` | Search Student Profile | Prompts for a name and roll number, then shows the student's marks | `Student_info.student_info()` |
| `2` | Calculate Result & Grade | Prints the student's total, average, percentage, and grade | `calculation.calculate_results()` |
| `3` | View All Students | Displays all records in a formatted table | `Student_info.display_student_table()` |
| `4` | Add Student | Prompts for a roll number, name, and five subject marks | `upload_data.update_data()` |
| `5` | Exit | Ends the application | `main.main()` |

Options 1, 2, and 4 end the current run after completing the action. Option 3 and invalid menu choices return to the menu.

### Results and Grading

`calculation.calculate_results()` prints a summary and returns a dictionary containing `total`, `average`, `percentage`, and `grade`.

- **Total** is the sum of the recorded marks.
- **Average** is the total divided by the number of subjects (or `0` if there are no marks).
- **Percentage** is calculated against a fixed maximum of 500 points.

`calculation.get_grade(percentage)` applies these thresholds:

| Percentage Range | Grade |
| :--- | :--- |
| `>= 90%` | `A+` |
| `>= 80%` and `< 90%` | `A` |
| `>= 70%` and `< 80%` | `B` |
| `>= 60%` and `< 70%` | `C` |
| `< 60%` | `Fail` |

### Sample Terminal Session

```text
========================================
     STUDENT MANAGEMENT SYSTEM
========================================
1. Search Student Profile
2. Calculate Student Result & Grade
3. View All Students Table
4. Create new user
5. Exit
========================================
Enter your choice (1-5): 1
Enter your name: KESHAV SHRIVASTAVA
Enter your RollNo: 101

--- Student Result Summary ---
Name       : KESHAV SHRIVASTAVA
Total      : 442 / 500
Average    : 88.40
Percentage : 88.40%
Grade      : A
```

## Student Data

Records are stored in `student.json` as a JSON object keyed by roll number. Keep the file valid JSON. Each record contains a name and marks for five subjects:

```json
{
    "101": {
        "name": "KESHAV SHRIVASTAVA",
        "marks": {
            "Data_Structure": 90,
            "Operating_System": 93,
            "Information_Technology": 94,
            "Math": 87,
            "C": 78
        }
    }
}
```

| Field | Type | Description |
| :--- | :--- | :--- |
| `<roll_no>` (top-level key) | `string` | Unique student roll number used for exact lookup |
| `name` | `string` | Student's full name, stored in uppercase and matched case-insensitively |
| `marks` | `object` | Mapping of subject names to numeric scores |
| `marks.Data_Structure` | `number` | Score in Data Structures |
| `marks.Operating_System` | `number` | Score in Operating Systems |
| `marks.Information_Technology` | `number` | Score in Information Technology (displayed under the `IT` column header) |
| `marks.Math` | `number` | Score in Mathematics |
| `marks.C` | `number` | Score in C Programming |

## Architecture

The application is written in Python and uses the standard-library `json` module for persistence.

| Module | Responsibility |
| :--- | :--- |
| `main.py` | Displays the menu and dispatches actions |
| `Student_info.py` | Loads student records, searches by name and roll number, and prints the cohort table |
| `calculation.py` | Calculates total, average, percentage, and grade |
| `upload_data.py` | Adds or replaces a record in `student.json` |

## Error Handling Notes

- Student lookup reports a missing or malformed `student.json` file and returns without a result.
- An unmatched student name and roll number cancels the lookup.
- The full-table view handles a missing file; malformed JSON is not currently handled by that view.
- Adding a student expects an existing, valid JSON file and integer marks.

## Author

**Keshav Shrivastava**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-80639A?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/keshav0shrivastava)
[![Instagram](https://img.shields.io/badge/Instagram-Follow-9B7BB5?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/__kesxhav__?dmpr=bWUxZTdmbDQ5dHdx)
[![Email](https://img.shields.io/badge/Email-Contact-B69ACB?style=for-the-badge&logo=gmail&logoColor=white)](mailto:dev0.1pentst@gmail.com)

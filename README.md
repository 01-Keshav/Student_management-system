# Student Management System

A lightweight Python command-line application for searching and adding student records, displaying formatted grade tables, and calculating results from a local JSON dataset.

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library%20Only-brightgreen)
![Status](https://img.shields.io/badge/Status-Active-blue)

## 📖 Overview

The **Student Management System** provides an interactive terminal menu backed by a local `student.json` file. It can look up students by name and roll number, calculate results, display all records, and add student records—with zero external package dependencies.

## ✨ Key Features

- **Interactive CLI Menu**: Continuous menu loop to search, calculate results, display records, add a student, or exit.
- **Case-Insensitive Profile Search**: Looks up students by matching the exact roll number string and uppercased student name (`.strip().upper()`).
- **Result & Grade Calculation**: Computes total marks (out of `500`), subject average, percentage (to two decimal places), and letter grade (`A+` to `Fail`).
- **Formatted Table View**: Renders individual or full-cohort records in fixed-width, 90-character-wide terminal tables.
- **Add Student Records**: Prompts for a roll number, name, and five subject marks, then saves the record to `student.json`.
- **Standalone Module Execution**: Supports running `calculation.py` directly for quick single-student result checks.
- **Graceful Input & File Error Handling**: Catches `EOFError`, `KeyboardInterrupt`, missing JSON files, and malformed JSON during student lookups.
- **Zero External Dependencies**: Uses only Python's built-in `json` module.

## 📂 Project Structure

```text
Student_management-system/
├── main.py            # CLI entry point, menu loop, and single-student table display
├── Student_info.py    # JSON data loader, student lookup prompt, and full-table renderer
├── calculation.py     # Result aggregation, percentage math, and grade assignment
├── upload_data.py     # Prompts for and saves a new student record
├── student.json       # Local dataset storing student roll numbers, names, and subject marks
├── .gitignore         # Ignores bytecode caches, virtual environments, secrets, and editor artifacts
└── README.md          # Project documentation
```

## ⚙️ Prerequisites & Installation

### Prerequisites

- **Python 3.8 or newer**.
- No third-party packages or `requirements.txt` are required.

### Setup

1. **Open the project folder** in your terminal (ensure your working directory is the project root so the app can locate `student.json`):

   ```bash
   cd Student_management-system
   ```

2. **(Optional) Create and activate a virtual environment**:

   **Windows (PowerShell):**

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Dependencies**: None required—the project relies strictly on the Python standard library.

## 🚀 Usage & Example Output

### Running the Application

Start the interactive CLI from the project root:

```bash
python main.py
```

You can also run the calculation module directly without the full menu:

```bash
python calculation.py
```

### Menu Options

| Option | Label | Action | Underlying Function |
| :--- | :--- | :--- | :--- |
| `1` | Search Student Profile | Prompts for student name and roll number, then displays that student's marks table | `Student_info.student_info()` (formatted in `main.py`) |
| `2` | Calculate Student Result & Grade | Looks up a student and prints total, average, percentage, and grade | `calculation.calculate_results()` |
| `3` | View All Students Table | Prints all student records from `student.json` in a formatted table | `Student_info.display_student_table()` |
| `4` | Create new user | Prompts for the roll number, name, and marks, then adds the student to `student.json` | `upload_data.update_data()` |
| `5` | Exit | Exits the application cleanly | Handled in `main.main()` |

### Grading Scale

`calculation.calculate_results()` looks up a student, prints the result summary, and returns a dictionary with `total`, `average`, `percentage`, and `grade`. The percentage is calculated against a fixed maximum of 500 points; the average is the total divided by the number of recorded subjects (or `0` when there are no marks).

The grade thresholds are defined in `calculation.get_grade(percentage)`:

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

==========================================================================================
Name                      Data_Structure   Operating_System   IT       Math     C       
==========================================================================================
KESHAV SHRIVASTAVA        90               93                 94       87       78
==========================================================================================

Enter your choice (1-5): 2
Enter your name: KESHAV SHRIVASTAVA
Enter your RollNo: 101

--- Student Result Summary ---
Name       : KESHAV SHRIVASTAVA
Total      : 442 / 500
Average    : 88.40
Percentage : 88.40%
Grade      : A

Enter your choice (1-5): 3

==========================================================================================
Roll No    Name                      Data_Structure   Operating_System   IT       Math     C       
==========================================================================================
101        KESHAV SHRIVASTAVA        90               93                 94       87       78
==========================================================================================

Enter your choice (1-5): 5
Exiting Student Management System. Goodbye!
```

## 🗄️ Data Schema

Student records are stored in `student.json` as a JSON object keyed by roll number string. Keep the file valid JSON; the application reads and rewrites the whole object when adding a student. When writing JSON in Python, use `json.dump(data, file, indent=4)` so indentation is whitespace and the file remains valid JSON.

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
| `name` | `string` | Student's full name stored in uppercase (matched case-insensitively on input) |
| `marks` | `object` | Mapping of subject names to numeric scores |
| `marks.Data_Structure` | `number` | Score in Data Structures |
| `marks.Operating_System` | `number` | Score in Operating Systems |
| `marks.Information_Technology` | `number` | Score in Information Technology (displayed under the `IT` column header) |
| `marks.Math` | `number` | Score in Mathematics |
| `marks.C` | `number` | Score in C Programming |

## 🏗️ Tech Stack & Architecture

- **Language**: Python 3
- **Standard Library**: `json` (for loading `student.json`)
- **External Libraries**: None

### Module Responsibilities

| Module | Functions | Imports | Role |
| :--- | :--- | :--- | :--- |
| `main.py` | `show_menu()`, `main()` | `Student_info` (`student_info`, `display_student_table`), `calculation` (`calculate_results`), `upload_data` (`update_data`) | Orchestrates the CLI loop, handles menu input and exit signals, and prints single-student tables |
| `Student_info.py` | `student_info()`, `display_student_table()` | `json` | Reads `student.json` with UTF-8 encoding, performs name + roll lookup, and renders all records |
| `calculation.py` | `get_grade(percentage)`, `calculate_results()` | `Student_info` (`student_info`) | Aggregates marks, computes average/percentage/grade, prints summary, and returns a result dict |
| `upload_data.py` | `update_data()` | `json` | Loads existing records, adds or replaces the entered roll number, and writes the complete JSON object |

### Module Flow

```text
main.py
 ├── imports student_info, display_student_table from Student_info.py ──▶ reads student.json
 ├── imports calculate_results from calculation.py
      └── imports student_info from Student_info.py ────────────────────▶ reads student.json
 └── imports update_data from upload_data.py ───────────────────────────▶ updates student.json
```

### Error Handling & Validation Behavior

- **Invalid menu choice**: Any entry outside `1`–`5` prints `"Invalid choice! Please enter a number between 1 and 5."` and re-displays the menu.
- **Interrupt / EOF handling**: `main()` exits cleanly on `EOFError` or `KeyboardInterrupt`; `student_info()` cancels lookup and returns `None`.
- **Missing or invalid JSON in lookup**: `student_info()` catches both `FileNotFoundError` and `json.JSONDecodeError`, prints `"Unable to read student.json."`, and returns `None`.
- **Missing JSON in full table view**: `display_student_table()` catches `FileNotFoundError` and prints `"student.json file not found!"` (it does not currently catch `json.JSONDecodeError`).
- **Adding a student**: `update_data()` expects `student.json` to already exist and contain valid JSON. It rewrites the whole file after loading its existing records.
- **Missing student match**: Returns `None` after printing `"Student not found."`; `calculate_results()` checks for `None` and prints `"Calculation cancelled because no valid student was loaded."`.

## 🔮 Future Enhancements

- **Complete CRUD Support**: Add menu actions to edit and delete records; creating records is already supported.
- **Consistent Error Handling & Validation**: Catch `json.JSONDecodeError` in `display_student_table()`, guard against missing subject keys or empty `marks` dictionaries.
- **Dynamic `max_total` & Relative File Paths**: Compute `max_total` dynamically (e.g., `len(marks) * 100`) and resolve `student.json` relative to `__file__` using `pathlib.Path` so the app runs from any working directory.
- **Automated Unit Tests**: Add `pytest` or `unittest` coverage for `get_grade()`, `calculate_results()`, and `student_info()` lookup edge cases.

## 👤 Author & License

Maintained as a Python CLI project.

<!-- No LICENSE file was found in the repository. -->

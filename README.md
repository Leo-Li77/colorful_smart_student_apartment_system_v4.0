# Colorful Smart Student Apartment System V4.0

[English](README.md) | [简体中文](README.zh-CN.md)

A command-line student apartment management system written in Python. It manages student
profiles and seven types of dormitory applications, with colored console output, input
validation at every step, and a browser-based dormitory agreement page.

This project is the Python port of the Java
[Colorful Smart Apartment System V4.0](https://github.com/Leo-Li77/Colorful-Smart-Apartment-System-Version-4.0.git).
The package layout, class responsibilities and menu behavior follow the original V4.0
architecture; package and module names are lowercased as Python conventions require.

## Features

- Add a new student and start a project in one step
- Start an additional project for an existing student by student ID
- Update a project's status: cancel, succeeded, or failed
- Display one student's projects or everyone's projects
- Open the dormitory agreement HTML page in the default browser
- Sort all students by student ID (selection sort, mirroring the original)
- Delete a student record by student ID
- Search students by name
- Save all student records to a JSON file and load them back later
- Colored console output using ANSI escape codes
- Strict input validation for names, student IDs, phone numbers and menu choices

## Tech Stack

- Python 3.10+ (uses the `match` statement, standard library only, no third-party packages)
- ANSI escape sequences for terminal colors
- `webbrowser` for opening the HTML agreement

## Project Structure

```
colorful_smart_student_apartment_system_v4.0/
├── main.py                  # Entry point: python main.py
├── pyproject.toml           # Packaging metadata and console script
├── README.md                # English documentation
├── README.zh-CN.md          # Chinese documentation
├── .gitignore
├── driver/
│   ├── __init__.py
│   └── driver.py            # Menu loop and option dispatch
├── files/
│   ├── __init__.py
│   └── accommodation_notice.html
├── function_store/
│   ├── __init__.py
│   ├── color_store.py       # ANSI color helpers
│   ├── functions.py         # Student lookup helpers
│   └── super_driver.py      # Student store and nine operations
├── student/
│   ├── __init__.py
│   └── student_apartment.py # Student model and application states
└── validations/
    ├── __init__.py
    └── validation.py        # Input validation rules
```

| Python module | Original Java class | Responsibility |
| --- | --- | --- |
| `driver/driver.py` | `Driver` | Program entry, main menu, option dispatch |
| `function_store/super_driver.py` | `SuperDriver` | Student store and all nine operations |
| `function_store/functions.py` | `Functions` | Search helpers over the student list |
| `function_store/color_store.py` | `ColorStore` | Colored console text |
| `student/student_apartment.py` | `StudentApartment` | Student data and seven application states |
| `validations/validation.py` | `Validation` | Validation of every input field |

## Requirements

- Python 3.10 or newer
- A terminal with ANSI color support. Windows Terminal, PowerShell 7 and the VS Code
  integrated terminal work out of the box; legacy `cmd.exe` may display raw escape codes.

## Getting Started

Run directly from the project root:

```bash
python main.py
```

Or install it as a package:

```bash
pip install -e .
colorful-apartment
```

## Usage

After launching, choose an option from the main menu. Option 1 must be used at least once
(or existing records loaded with option 11) before the other operations have data to work
with; otherwise a hint is printed.

| Option | Operation |
| --- | --- |
| `0` | Exit the program |
| `1` | Add a new student and start a project |
| `2` | Start a project for an existing student |
| `3` | Update a project's status |
| `4` | Display one student's projects |
| `5` | Display everyone's projects |
| `6` | Open the accommodation agreement in the browser |
| `7` | Sort students by student ID and display everyone's projects |
| `8` | Delete a student from the list |
| `9` | Search students by name |
| `10` | Save all student records to a JSON file |
| `11` | Load student records from the JSON file |

Every operation re-validates input and re-prompts until the value is acceptable.

## Project Status Codes

Each student has seven applications plus the accommodation notice slot. The status values
are stored as integers and rendered as text:

| Code | Meaning |
| --- | --- |
| `0` | Not in Progress |
| `1` | In Progress |
| `2` | Processing Succeeded |
| `3` | Processing Failed |

A freshly added student starts with all applications "Not in Progress". Status changes only
apply to applications that are currently "In Progress".

## Validation Rules

| Field | Rule |
| --- | --- |
| Name | At least 2 characters after trimming spaces |
| Student ID | Exactly 12 characters, all numeric, not already registered |
| Phone number | Exactly 11 characters, all numeric |
| Menu choice | Integer within the offered range |

## Data Persistence

Options 10 and 11 snapshot the student store to `students.json` in the current working
directory using the standard `json` module. The file is a list of records:

```json
[
  {
    "name": "Alice Li",
    "studentID": "123456789012",
    "phoneNumber": "13800138000",
    "iterms": [0, 0, 2, 0, 0, 0, 0, 0]
  }
]
```

- Saving overwrites the file with the current list.
- Loading replaces the in-memory list and reports how many records were loaded.
- A missing, malformed or structurally invalid file is rejected with a red message, and the
  current in-memory data is left untouched.

## Notes on the Python Port

- Packages are lowercase (`Driver` → `driver`) and live directly under the project root;
  class and method names are kept identical to the Java version so the two codebases can be
  compared side by side.
- `Driver.main` became `main()` in `driver.py`, plus a `main.py` wrapper at the project root.
- Option 6 opens the packaged HTML file directly instead of copying it to a temporary file.
- Messages, colors, menu text, the selection-sort algorithm and the status transition rules
  are unchanged.

## Version History

- V1.0: [Smart Apartment System V1.0](https://github.com/Leo-Li77/Smart-Apartment-System-Verion-1.0.git)
- V2.0: [Smart Apartment System V2.0](https://github.com/Leo-Li77/Smart-Apartment-System-Version-2.0.git)
- V2.5: [Smart Apartment System V2.5](https://github.com/Leo-Li77/Smart-Apartment-System-Version-2.5-.git)
- V3.0: [Smart Apartment System V3.0](https://github.com/Leo-Li77/Smart-Apartment-System-Version-3.0.git)
- V4.0 (Java): [Colorful Smart Apartment System V4.0](https://github.com/Leo-Li77/Colorful-Smart-Apartment-System-Version-4.0.git)
- V4.0 (Python): this repository

Version 4.0 highlights: a new underlying architecture, name-based search, source files
organized into packages, extensive validation for stability, richer colors with red error
messages, and cleaner inheritance without redundant code.

## Team (Java V4.0)

- **Leo Li (Jinyu Li)**: theme, project structure, code, testing and debugging, video
  guideline, README
- **Janser Zhou**: video shooting, program testing, problem feedback
- **Ethan Tian**: video editing, program testing, problem feedback

Release date of V4.0: 2025-12-09.

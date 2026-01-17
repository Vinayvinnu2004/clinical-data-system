# Clinical Data Validation & Management System

## What this project does
This project is a simple backend system built using Python and SQLite.
It simulates how clinical trial participant data is validated and stored
before being used in real software systems.

The program reads participant data from a CSV file, checks whether the
data follows required rules, stores only valid records in a database,
and reports errors for invalid records.

---

## Why validation matters
In clinical and healthcare systems, data accuracy is critical.
Invalid data (wrong age, incorrect date format, or invalid gender values)
can lead to incorrect analysis and serious business or regulatory issues.

This project ensures:
- Only valid data is stored in the database
- Invalid data is detected early
- Clear error messages explain why a record is rejected

---

## How to run the project

### Prerequisites
- Python 3 installed
- VS Code or any Python editor

### Steps to run
1. Open terminal in the project root folder (`clinical-data-system`)
2. Run the following command:


The program will:
- Read data from `data/participants.csv`
- Validate each record
- Insert valid records into SQLite database
- Print errors for invalid records
- Display stored records for a given trial ID

---

## Sample output

Inserted: {'participant_id': '1', 'age': '25', 'gender': 'M', 'trial_id': 'T1001', 'enrollment_date': '2024-06-01'}

Invalid record: {'participant_id': '2', 'age': '17', 'gender': 'F', 'trial_id': 'T1001', 'enrollment_date': '2024-06-05'}
Errors: ['Age must be between 18 and 80']

Participants for trial T1001:
(1, 25, 'M', 'T1001', '2024-06-01')
# CLI Student Record Manager

A Chapter 2 mini project for managing student records from the terminal.

## Run

Open a terminal in this folder and run:

```powershell
python student_record_manager.py
```

The program creates `students.csv` automatically and saves each change. Option 7 also creates a readable `student_report.txt`.

## Features

- Add, list, search, update, and delete student records
- Persistent CSV storage and a text-file report
- Input validation and custom exceptions
- Grade calculation from marks

## Chapter 2 concepts used

| Concept | Used in the project |
| --- | --- |
| Lists, tuples, sets | Lists of results; a set comprehension collects unique courses |
| Dictionaries and comprehensions | Records are stored in a dictionary keyed by roll number; list/dict/set comprehensions are used |
| File handling | `csv.DictReader`, `csv.DictWriter`, and a `.txt` report |
| Exception handling | `try/except` validation plus custom `StudentError` classes |
| OOP | `Person`, `Student`, and `StudentRecordManager` classes |
| Inheritance and polymorphism | `Student(Person)` inherits name/age setup and defines its own display behavior with `__str__` |
| Encapsulation | Manager storage and filename are private attributes |

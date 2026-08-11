"""CLI Student Record Manager.

Run this file from a terminal with: python student_record_manager.py
Student records are saved automatically to students.csv in this folder.
"""

import csv
from pathlib import Path


DATA_FILE = Path(__file__).with_name("students.csv")
REPORT_FILE = Path(__file__).with_name("student_report.txt")


class StudentError(Exception):
    """Base exception for student-record errors."""


class DuplicateStudentError(StudentError):
    """Raised when a roll number already exists."""


class StudentNotFoundError(StudentError):
    """Raised when no student has the requested roll number."""


class Person:
    """Parent class used to demonstrate inheritance."""

    def __init__(self, name, age):
        self.name = name.title()
        self.age = age


class Student(Person):
    """A student is a Person with a roll number, course, and marks."""

    def __init__(self, roll_no, name, age, course, marks):
        super().__init__(name, age)
        self.roll_no = roll_no.upper()
        self.course = course.title()
        self.marks = marks

    def grade(self):
        if self.marks >= 80:
            return "A"
        if self.marks >= 60:
            return "B"
        if self.marks >= 40:
            return "C"
        return "F"

    def to_dict(self):
        """Convert this object to a dictionary for CSV writing."""
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "marks": self.marks,
        }

    def __str__(self):
        return (
            f"{self.roll_no:<10} {self.name:<22} {self.age:<5} "
            f"{self.course:<18} {self.marks:<7.1f} {self.grade()}"
        )


class StudentRecordManager:
    """Stores Student objects and handles file operations."""

    def __init__(self, filename=DATA_FILE):
        self.__filename = Path(filename)  # private attribute: encapsulation
        self.__students = {}  # dictionary: roll number -> Student
        self.load_records()

    def load_records(self):
        """Read existing records from CSV, if the file exists."""
        if not self.__filename.exists():
            return

        try:
            with self.__filename.open("r", newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    student = Student(
                        row["roll_no"], row["name"], int(row["age"]),
                        row["course"], float(row["marks"]),
                    )
                    self.__students[student.roll_no] = student
        except (OSError, KeyError, ValueError) as error:
            print(f"Warning: could not load saved records: {error}")

    def save_records(self):
        """Write all current records to CSV."""
        fields = ["roll_no", "name", "age", "course", "marks"]
        with self.__filename.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(student.to_dict() for student in self.__students.values())

    def add_student(self, student):
        if student.roll_no in self.__students:
            raise DuplicateStudentError(f"Roll number {student.roll_no} already exists.")
        self.__students[student.roll_no] = student
        self.save_records()

    def get_student(self, roll_no):
        try:
            return self.__students[roll_no.upper()]
        except KeyError as error:
            raise StudentNotFoundError("Student not found.") from error

    def update_marks(self, roll_no, marks):
        student = self.get_student(roll_no)
        student.marks = marks
        self.save_records()

    def delete_student(self, roll_no):
        student = self.get_student(roll_no)
        del self.__students[student.roll_no]
        self.save_records()

    def all_students(self):
        return sorted(self.__students.values(), key=lambda student: student.roll_no)

    def search(self, keyword):
        keyword = keyword.lower()
        # List comprehension searches nested object attributes.
        return [student for student in self.__students.values()
                if keyword in student.name.lower() or keyword in student.course.lower()]

    def summary(self):
        students = self.all_students()
        if not students:
            return "No records available."
        courses = {student.course for student in students}  # set comprehension
        average = sum(student.marks for student in students) / len(students)
        return f"Students: {len(students)} | Courses: {', '.join(sorted(courses))} | Average marks: {average:.1f}"

    def export_report(self, filename=REPORT_FILE):
        with Path(filename).open("w", encoding="utf-8") as file:
            file.write("STUDENT RECORD REPORT\n")
            file.write("=" * 72 + "\n")
            file.write(self.summary() + "\n\n")
            file.write(table_header() + "\n")
            file.write("-" * 72 + "\n")
            for student in self.all_students():
                file.write(str(student) + "\n")


def table_header():
    return f"{'ROLL NO':<10} {'NAME':<22} {'AGE':<5} {'COURSE':<18} {'MARKS':<7} GRADE"


def read_number(prompt, minimum, maximum, integer=False):
    """Read and validate a numeric input using exception handling."""
    while True:
        try:
            value = int(input(prompt)) if integer else float(input(prompt))
            if not minimum <= value <= maximum:
                raise ValueError(f"Enter a value from {minimum} to {maximum}.")
            return value
        except ValueError as error:
            print(f"Invalid input: {error}")


def print_students(students):
    if not students:
        print("No matching records found.")
        return
    print("\n" + table_header())
    print("-" * 72)
    for student in students:
        print(student)


def add_student_ui(manager):
    roll_no = input("Roll number: ").strip()
    name = input("Name: ").strip()
    course = input("Course: ").strip()
    if not roll_no or not name or not course:
        raise ValueError("Roll number, name, and course cannot be empty.")
    age = read_number("Age (3-120): ", 3, 120, integer=True)
    marks = read_number("Marks (0-100): ", 0, 100)
    manager.add_student(Student(roll_no, name, age, course, marks))
    print("Student added successfully.")


def main():
    manager = StudentRecordManager()
    actions = {
        "1": "Add student", "2": "View all students", "3": "Search student",
        "4": "Update marks", "5": "Delete student", "6": "Show summary",
        "7": "Export text report", "0": "Exit",
    }

    while True:
        print("\n--- Student Record Manager ---")
        for key, label in actions.items():
            print(f"{key}. {label}")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                add_student_ui(manager)
            elif choice == "2":
                print_students(manager.all_students())
            elif choice == "3":
                print_students(manager.search(input("Name or course to search: ").strip()))
            elif choice == "4":
                roll_no = input("Roll number: ").strip()
                marks = read_number("New marks (0-100): ", 0, 100)
                manager.update_marks(roll_no, marks)
                print("Marks updated successfully.")
            elif choice == "5":
                manager.delete_student(input("Roll number: ").strip())
                print("Student deleted successfully.")
            elif choice == "6":
                print(manager.summary())
            elif choice == "7":
                manager.export_report()
                print(f"Report saved to {REPORT_FILE.name}.")
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Please choose a valid menu option.")
        except (StudentError, ValueError, OSError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()

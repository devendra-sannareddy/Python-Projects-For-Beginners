
import json
import os

FILE_NAME = "students.json"

# Load existing student records
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        students = json.load(file)
else:
    students = []


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "Fail"


def add_student():
    name = input("Enter student name: ")
    roll_number = input("Enter roll number: ")

    marks = []

    for i in range(1, 4):
        while True:
            mark = float(input(f"Enter subject {i} marks (0-100): "))

            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Please enter marks between 0 and 100.")

    total = sum(marks)
    average = total / 3
    grade = calculate_grade(average)

    student = {
        "name": name,
        "roll_number": roll_number,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade
    }

    students.append(student)

    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

    print("Student added successfully!")


def view_students():
    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nName:", student["name"])
        print("Roll Number:", student["roll_number"])
        print("Marks:", student["marks"])
        print("Total:", student["total"])
        print("Average:", student["average"])
        print("Grade:", student["grade"])


def search_student():
    roll_number = input("Enter roll number to search: ")

    for student in students:
        if student["roll_number"] == roll_number:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_number"])
            print("Marks:", student["marks"])
            print("Total:", student["total"])
            print("Average:", student["average"])
            print("Grade:", student["grade"])
            return

    print("Student not found.")


while True:
    print("\n===== STUDENT GRADE MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Please try again.")

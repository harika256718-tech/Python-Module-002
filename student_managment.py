import csv
import os

FILE_NAME = "students.csv"


def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    course = input("Enter Course: ")

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["ID", "Name", "Age", "Course"])

        writer.writerow([student_id, name, age, course])

    print("Student added successfully!")


def view_students():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                print(row)

    except FileNotFoundError:
        print("No student records found!")


def search_student():
    student_id = input("Enter Student ID to search: ")

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if row and row[0] == student_id:
                    print("Student Found:", row)
                    return

        print("Student not found!")

    except FileNotFoundError:
        print("File not found!")


def delete_student():
    student_id = input("Enter Student ID to delete: ")

    try:
        with open(FILE_NAME, "r") as file:
            rows = list(csv.reader(file))

        updated_rows = [
            row for row in rows
            if not row or row[0] != student_id
        ]

        if len(updated_rows) == len(rows):
            print("Student not found!")
            return

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(updated_rows)

        print("Student deleted successfully!")

    except FileNotFoundError:
        print("File not found!")


def main():
    while True:
        print("\n--- Student Record Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_student()
            elif choice == 2:
                view_students()
            elif choice == 3:
                search_student()
            elif choice == 4:
                delete_student()
            elif choice == 5:
                print("Thank you!")
                break
            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid number!")


if __name__ == "__main__":
    main()

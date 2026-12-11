# Python Functions - Module 02

def student_details(name, roll_no):
    return f"Student Name: {name}\nRoll Number: {roll_no}"


def calculate_total(marks1, marks2, marks3):
    return marks1 + marks2 + marks3


def main():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")

    print(student_details(name, roll_no))

    total = calculate_total(85, 90, 95)
    print("Total Marks:", total)


if __name__ == "__main__":
    main()

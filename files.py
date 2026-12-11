# File Handling in Python

# Writing data into a file
with open("student.txt", "w") as file:
    file.write("Welcome to Student Record Management System")

# Reading data from a file
with open("student.txt", "r") as file:
    content = file.read()
    print(content)


"""
YuvaIntern - Task 2: Core Concepts and Skills
Python practical exercises 1-10
"""

# Exercise 1: Variables and Data Types
print("\n========== EXERCISE 1: VARIABLES ==========")

student_name = "Siva Kumar Reddy"
age = 21
average = 82.5
is_enrolled = True

print("Name:", student_name)
print("Age:", age)
print("Average:", average)
print("Enrolled:", is_enrolled)
print("Name type:", type(student_name).__name__)
print("Age type:", type(age).__name__)


# Exercise 2: Operators
print("\n========== EXERCISE 2: OPERATORS ==========")

a = 15
b = 4

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Remainder:", a % b)
print("Comparison (15 > 4):", a > b)


# Exercise 3: Conditional Statements
print("\n========== EXERCISE 3: CONDITIONS ==========")

mark = 82

if mark >= 90:
    grade = "A"
elif mark >= 75:
    grade = "B"
elif mark >= 50:
    grade = "C"
else:
    grade = "Fail"

print("Mark:", mark)
print("Grade:", grade)


# Exercise 4: For and While Loops
print("\n========== EXERCISE 4: LOOPS ==========")

print("For loop:")
for number in range(1, 6):
    print(number)

print("While loop:")
count = 3
while count > 0:
    print(count)
    count -= 1


# Exercise 5: Functions
print("\n========== EXERCISE 5: FUNCTIONS ==========")

def calculate_total(price, quantity):
    return price * quantity

total = calculate_total(250, 3)
print("Price:", 250)
print("Quantity:", 3)
print("Total:", total)


# Exercise 6: Lists and Dictionaries
print("\n========== EXERCISE 6: COLLECTIONS ==========")

subjects = ["Python", "Mathematics", "Database"]
student = {
    "name": student_name,
    "course": "Python",
    "mark": 82
}

subjects.append("Programming")
student["mark"] = 85

print("Subjects:", subjects)
print("Updated student:", student)
print("First subject:", subjects[0])


# Exercise 7: File Handling
print("\n========== EXERCISE 7: FILE HANDLING ==========")

file_name = "student_data.txt"

with open(file_name, "w") as file:
    file.write("Student: Siva Kumar Reddy\n")
    file.write("Course: Python Developer\n")
    file.write("Score: 82\n")

with open(file_name, "r") as file:
    content = file.read()

print("File content:")
print(content)
print("File created and read successfully.")


# Exercise 8: Exception Handling
print("\n========== EXERCISE 8: EXCEPTIONS ==========")

try:
    number = 10
    divisor = 0
    result = number / divisor
    print("Result:", result)
except ZeroDivisionError:
    print("Error handled: Division by zero is not allowed.")
finally:
    print("Exception handling completed.")


# Exercise 9: Object-Oriented Programming
print("\n========== EXERCISE 9: OOP ==========")

class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def display_details(self):
        print("Student:", self.name)
        print("Course:", self.course)

student1 = Student("Siva Kumar Reddy", "Python Development")
student1.display_details()


# Exercise 10: Student Marks Calculator
print("\n========== EXERCISE 10: MINI PROJECT ==========")

def calculate_result(name, marks):
    total = sum(marks)
    average = total / len(marks)

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 50:
        grade = "C"
    else:
        grade = "Fail"

    print("Student Name:", name)
    print("Marks:", marks)
    print("Total Marks:", total)
    print("Average Marks:", average)
    print("Final Grade:", grade)

student_marks = [85, 90, 80, 75, 90]
calculate_result("Siva Kumar Reddy", student_marks)

print("\n========== ALL 10 EXERCISES COMPLETED ==========")

# Student Grade Manager

students = []

# Function to add student
def add_student():
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    
    students.append({"name": name, "marks": marks})
    print("Student added successfully!\n")

# Function to calculate grade
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"

# Function to display students
def display_students():
    if not students:
        print("No student data available.\n")
        return
    
    print("\nStudent Records:")
    for student in students:
        grade = calculate_grade(student["marks"])
        print(f"Name: {student['name']}, Marks: {student['marks']}, Grade: {grade}")
    print()

# Function to calculate average
def average_marks():
    if not students:
        print("No data to calculate average.\n")
        return
    
    total = sum(student["marks"] for student in students)
    avg = total / len(students)
    print(f"Average Marks: {avg:.2f}\n")

# Main menu
while True:
    print("1. Add Student")
    print("2. Display Students")
    print("3. Show Average Marks")
    print("4. Exit")
    
    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        display_students()
    elif choice == '3':
        average_marks()
    elif choice == '4':
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.\n")
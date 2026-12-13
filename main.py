print("Welcome to Student Management System")

while True:
    print("""
    ================================
    Student Management System
    ================================
    1. Add Student
    2. View Students
    3. Search Student
    4. Update Student
    5. Delete Student
    6. Deleted Students
    7. Restore Student
    8. Dashboard & Reports
    9. Exit
    ================================
    """)

    try:
        # Take user input
        choice = int(input("Enter your choice: "))

    except ValueError:
        # Show error message
        print("Invalid input. Please enter a number.")
        continue
    
    if choice == 1:
        print("You selected option 1: Add Student")
    elif choice == 2:
        print("You selected option 2: View Students")
    elif choice == 3:
        print("You selected option 3: Search Student")
    elif choice == 4:
        print("You selected option 4: Update Student")
    elif choice == 5:
        print("You selected option 5: Delete Student")
    elif choice == 6:
        print("You selected option 6: Deleted Students")
    elif choice == 7:
        print("You selected option 7: Restore Student")
    elif choice == 8:
        print("You selected option 8: Dashboard & Reports")
    elif choice == 9:
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please select a valid option.")

# show menu function
def show_menu():
    # Display menu here
        print("""
        ================================
        Student Management System
        ================================
        1. Add Student
        2. View Students
        3. Search Student
        4. Update Student
        5. Delete Student
        6. Deleted Students
        7. Restore Student
        8. Dashboard & Reports
        9. Exit
        ================================
        """)

show_menu()

# create a function to show username
def welcome_user(username):
    print(f"Welcome {username} to Student Management System!")
    
    
# create a student list 

# create a student dictionary 

students = []

student = {
    "id": 1,
    "name": "John Doe",
    "age": 20,
    "course": "Python Programming"
}

students.append(student)

student1 = {
    "id": 2,
    "name": "Rahul",
    "age": 22,
    "course": "Django"
}

students.append(student1)

print("Current Students:",students)

# view student
def view_students():  
    if not students:
        print("No students found.")
        return  
    for student in students:
        print("--------------------")
        print(f"ID: {student['id']}")
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Course: {student['course']}")

view_students()

# add student function
def add_student():
    student_id = len(students) + 1
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter student course: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    print(f"Student {name} added successfully!")

add_student()
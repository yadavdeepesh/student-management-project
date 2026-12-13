# def check_even_odd(num):
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"
    
# result = check_even_odd(4)  # Output: "Even"
# print(result)

# sum of list of all numbers 
# def calculate_total(numbers):
#     total = 0
#     for num in numbers:
#         total += num
#     return total    

# result = calculate_total([10, 20, 30, 40])
# print(result)

# count the even number in the list

# def count_even_numbers(numbers):
#     count = 0
#     for num in numbers:
#         if num % 2 == 0:
#             count += 1
#     return count 

# result = count_even_numbers([10, 15, 20, 23, 30])
# print(result)

# Count Positive Numbers

# def count_positive(numbers):
#     count = 0
#     for num in numbers:
#         if num > 0:
#             count += 1
#     return count
# result = count_positive([-5, 10, 0, 20, -2, 30])
# print(result)

# Count Negative Numbers

# def count_negative(numbers):
#     count = 0
#     for num in numbers:
#         if num < 0:
#             count += 1
#     return count
# result = count_negative([-5, 10, 0, 20, -2, 30])
# print(result)   

# Count zero Numbers
# def count_zeros(numbers):
#     count = 0
#     for num in numbers:
#         if num == 0:
#             count += 1
#     return count
# result = count_zeros([-5, 10, 0, 20, 0, -2, 0])
# print(result)         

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
    else:
        print("Current Students:")
        for student in students:
            print(f"ID: {student['id']}, Name: {student['name']}, Age: {student['age']}, Course: {student['course']}")

view_students()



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
view_students()
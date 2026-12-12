print("Welcome to Student Management System")

print("""================================
 Student Management System
================================""")
print(
"""1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Deleted Students
7. Restore Student
8. Dashboard & Reports
9. Exit
================================""")

choice = int(input("Enter your choice: "))
print("You selected option:", choice)
while choice < 1 or choice > 9:
    print("Invalid choice. Please select a valid option.")
    choice = int(input("Enter your choice: "))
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
else:
    print("Invalid choice. Please select a valid option.")
    
    

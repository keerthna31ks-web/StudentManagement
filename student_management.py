students = []

def add_student():
    name = input("Enter student name: ")
    age = input("Enter age: ")
    department = input("Enter department: ")

    student = {
        "Name": name,
        "Age": age,
        "Department": department
    }

    students.append(student)
    print("Student added successfully!\n")


def view_students():
    if len(students) == 0:
        print("No student records found.\n")
    else:
        print("\nStudent Records:")
        for i, student in enumerate(students, start=1):
            print(f"\nStudent {i}")
            print("Name:", student["Name"])
            print("Age:", student["Age"])
            print("Department:", student["Department"])
        print()


def search_student():
    search_name = input("Enter student name to search: ")

    found = False

    for student in students:
        if student["Name"].lower() == search_name.lower():
            print("\nStudent Found!")
            print("Name:", student["Name"])
            print("Age:", student["Age"])
            print("Department:", student["Department"])
            found = True
            print()

    if not found:
        print("Student not found.\n")


while True:
    print("===== Student Record Management System =====")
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
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.\n")
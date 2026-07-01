# Student Management System

students = []

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = input("Enter student age: ")
        major = input("Enter student major: ")

        student = {
            "Name": name,
            "Age": age,
            "Major": major
        }

        students.append(student)
        print("Student added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No students found.")
        else:
            print("\nStudent List:")
            for student in students:
                print("----------------------")
                print("Name :", student["Name"])
                print("Age  :", student["Age"])
                print("Major:", student["Major"])

    elif choice == "3":
        search = input("Enter student name: ")
        found = False

        for student in students:
            if student["Name"].lower() == search.lower():
                print("Student Found:")
                print("Name :", student["Name"])
                print("Age  :", student["Age"])
                print("Major:", student["Major"])
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")

students = []

while True:
    print("\n1. Add student")
    print("2. View students")
    print("3. Update student")
    print("4. Delete student")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter student name: ")
        students.append(name)
        print("Student added successfully")

    elif choice == 2:
        print("Student list:")
        if students:
            for student in students:
                print(student)
        else:
            print("No students found")

    elif choice == 3:
        old_name = input("Enter student name to update: ")

        if old_name in students:
            new_name = input("Enter new name: ")
            index = students.index(old_name)
            students[index] = new_name
            print("Student updated successfully")
        else:
            print("Student not found")

    elif choice == 4:
        name = input("Enter student name to delete: ")

        if name in students:
            students.remove(name)
            print("Student deleted successfully")
        else:
            print("Student not found")

    elif choice == 5:
        print("Thank you!")
        break

    else:
        print("Invalid choice")

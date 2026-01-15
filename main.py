def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")

    file = open("students.txt", "a")
    file.write(roll + "," + name + "," + marks + "\n")
    file.close()

    print("Student added successfully!\n")


def view_students():
    try:
        file = open("students.txt", "r")
        print("\n--- Student Records ---")
        for line in file:
            roll, name, marks = line.strip().split(",")
            print("Roll:", roll, "| Name:", name, "| Marks:", marks)
        print()
        file.close()
    except:
        print("No records found.\n")


while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.\n")

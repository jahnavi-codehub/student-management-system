def add_student():
    with open("students.txt", "a") as f:
        name = input("Enter name: ")
        roll = input("Enter roll number: ")
        marks = input("Enter marks: ")
        f.write(f"{name},{roll},{marks}\n")
    print("Student added successfully")

def view_students():
    try:
        with open("students.txt", "r") as f:
            print("\nName | Roll | Marks")
            for line in f:
                print(line.strip())
    except FileNotFoundError:
        print("No records found")

def search_student():
    roll = input("Enter roll number to search: ")
    found = False
    with open("students.txt", "r") as f:
        for line in f:
            if roll in line:
                print("Record found:", line.strip())
                found = True
    if not found:
        print("Student not found")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        break
    else:
        print("Invalid choice")

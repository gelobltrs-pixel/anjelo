class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade


students = []
running = True

while running:
    print("\n--- Student Management System ---")
    print("1. Add student")
    print("2. View student list")
    print("3. Update student")
    print("4. Delete student")
    print("5. Class average")
    print("6. Highest grade")
    print("7. Lowest grade")
    print("8. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter student name: ")
        try:
            grade = float(input("Enter grade: "))
            students.append(Student(name, grade))
            print("Student added!")
        except:
            print("Invalid grade.")

    elif choice == "2":
        if not students:
            print("No students found.")
        else:
            print("\n--- Student List ---")
            for i in range(len(students)):
                print(f"{i+1}. {students[i].name} - {students[i].grade}")

    elif choice == "3":
        try:
            index = int(input("Enter student number: ")) - 1
            if 0 <= index < len(students):
                students[index].name = input("Enter new name: ")
                students[index].grade = float(input("Enter new grade: "))
                print("Student updated!")
            else:
                print("Invalid number.")
        except:
            print("Invalid input.")

    elif choice == "4":
        try:
            index = int(input("Enter student number: ")) - 1
            if 0 <= index < len(students):
                students.pop(index)
                print("Student deleted!")
            else:
                print("Invalid number.")
        except:
            print("Invalid input.")

    elif choice == "5":
        if not students:
            print("No students.")
        else:
            total = sum(s.grade for s in students)
            print("Class average:", round(total / len(students), 2))

    elif choice == "6":
        if not students:
            print("No students.")
        else:
            top = max(students, key=lambda s: s.grade)
            print("Highest:", top.name, "-", top.grade)

    elif choice == "7":
        if not students:
            print("No students.")
        else:
            low = min(students, key=lambda s: s.grade)
            print("Lowest:", low.name, "-", low.grade)

    elif choice == "8":
        print("Exiting...")
        running = False

    else:
        print("Invalid choice.")
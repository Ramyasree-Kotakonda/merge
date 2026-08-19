class Student:
    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name
        self.marks = marks

    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 35:
            return "Pass"
        return "Fail"

students = []

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        sid = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        marks = float(input("Enter Marks: "))
        students.append(Student(sid, name, marks))
        print("Student added successfully!")

    elif choice == "2":
        if not students:
            print("No student records found.")
        else:
            print("\nStudent Details")
            print("-" * 45)
            for s in students:
                print(f"ID: {s.student_id}")
                print(f"Name: {s.name}")
                print(f"Marks: {s.marks}")
                print(f"Grade: {s.grade()}")
                print("-" * 45)

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")
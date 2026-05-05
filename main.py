class Student:
    def __init__(self, student_id, name, grade):
        self.id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "grade": self.grade
        }
import json
import os
from student1 import Student

class Manager:
    def __init__(self, filename):
        self.filename = filename
        self.students = []
        self.load_from_file()

    def load_from_file(self):
        if not os.path.exists(self.filename):
            self.students = []
            return

        with open(self.filename, "r") as file:
            try:
                data = json.load(file)
                self.students = [Student(**s) for s in data]
            except json.JSONDecodeError:
                self.students = []

    def save_to_file(self):
        with open(self.filename, "w") as file:
            json.dump([s.to_dict() for s in self.students], file, indent=4)

    def is_unique_id(self, student_id):
        return all(s.id != student_id for s in self.students)

    def add_student(self):
        student_id = int(input("Enter ID: "))

        if not self.is_unique_id(student_id):
            print("❌ ID already exists!")
            return

        name = input("Enter Name: ")
        grade = input("Enter Grade: ")

        self.students.append(Student(student_id, name, grade))
        self.save_to_file()
        print("✅ Student added successfully!")

    def update_student(self):
        student_id = int(input("Enter ID to update: "))

        for s in self.students:
            if s.id == student_id:
                s.name = input("Enter new Name: ")
                s.grade = input("Enter new Grade: ")
                self.save_to_file()
                print("✅ Updated successfully!")
                return

        print("❌ Student not found!")

    def delete_student(self):
        student_id = int(input("Enter ID to delete: "))

        for s in self.students:
            if s.id == student_id:
                self.students.remove(s)
                self.save_to_file()
                print("✅ Deleted successfully!")
                return

        print("❌ Student not found!")

    def list_students(self):
        if not self.students:
            print("No records found.")
            return

        print("\nID\tName\tGrade")
        print("-" * 25)

        for s in self.students:
            print(f"{s.id}\t{s.name}\t{s.grade}")
from manager import Manager

def main():
    manager = Manager("data.json")

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.update_student()
        elif choice == "3":
            manager.delete_student()
        elif choice == "4":
            manager.list_students()
        elif choice == "5":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
[]
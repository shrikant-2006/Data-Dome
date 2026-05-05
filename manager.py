import json
import os
class Manager:
    def __init__(self, filename):
        self.filename = filename
        self.students = []
        self.load_from_file()

    def load_from_file(self):
        if not os.path.exists(self.filename):
            return   # ❌ BUG: students list initialize नहीं हो रही properly

        with open(self.filename, "r") as file:
            data = json.load(file)  # ❌ BUG: crash if file empty/corrupt
            self.students = [Student(**s) for s in data]

    def save_to_file(self):
        with open(self.filename, "w") as file:
            # ❌ BUG: wrong method name (toDict instead of to_dict)
            json.dump([s.toDict() for s in self.students], file, indent=4)

    def is_unique_id(self, student_id):
        # ❌ BUG: logic उल्टा है (duplicate allow करेगा)
        for s in self.students:
            if s.id != student_id:
                return True
        return False

    def add_student(self):
        student_id = int(input("Enter ID: "))

        if not self.is_unique_id(student_id):
            print("ID already exists!")
            return

        name = input("Enter Name: ")
        grade = input("Enter Grade: ")

        self.students.append(Student(student_id, name, grade))
        self.save_to_file()
        print("Student added!")

    def list_students(self):
        print("\nID\tName\tGrade")
        print("-" * 25)

        # ❌ BUG: will crash if list empty? (no check)
        for s in self.students:
            print(s.id, s.name, s.grade)
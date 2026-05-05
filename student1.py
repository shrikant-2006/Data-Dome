class Student:
    def __init__(self, student_id, name, grade):
        self.id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        # ❌ BUG: wrong keys (manager expects id, name, grade)
        return {
            "student_id": self.id,
            "student_name": self.name,
            "student_grade": self.grade
        }
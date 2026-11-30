
from dataclasses import dataclass, field

GRADE_POINTS = {
    "A": 4.0,
    "B+": 3.5,
    "B": 3.0,
    "C+": 2.5,
    "C": 2.0,
    "D": 1.0,
    "F": 0.0
}


@dataclass
class Student:
    name: str
    student_id: str
    registered: bool = False
    courses: list = field(default_factory=list)

    def add_course(self, course, credits, grade):
        self.courses.append((course, credits, grade))

    def gpa(self):
        total_credits = sum(c for _, c, _ in self.courses)

        if total_credits == 0:
            return 0.0

        points = sum(GRADE_POINTS[g] * c for _, c, g in self.courses)

        return points / total_credits

    def registration_status(self):
        if self.registered:
            return "Registered"
        else:
            return "Not registered"

    def display(self):
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Status:", self.registration_status())

        for course, credits, grade in self.courses:
            print(course, "-", credits, "credits, Grade:", grade)

        print("GPA:", round(self.gpa(), 2))


s = Student("Kofi Mensah", "10234567", registered=True)

s.add_course("Data Structures", 3, "A")
s.add_course("Database Systems", 3, "B+")
s.add_course("Digital Electronics", 2, "B")

s.display()
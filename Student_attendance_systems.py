# SEN 201 ASSIGNMENT
# Project Title: Student Attendance System
# This implementation follows the SDLC explanation used in the design

class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.attendance = []

    def view_attendance(self):
        print(f"Attendance record for {self.name}: {self.attendance}")


class Teacher:
    def __init__(self, name):
        self.name = name

    def mark_attendance(self, student, status):
        student.attendance.append(status)
        print(f"{self.name} marked {status} for {student.name}")


# Program Execution
student1 = Student("Alice", "S001")
student2 = Student("Bob", "S002")

teacher = Teacher("Mr. John")

teacher.mark_attendance(student1, "Present")
teacher.mark_attendance(student2, "Absent")

student1.view_attendance()
student2.view_attendance()

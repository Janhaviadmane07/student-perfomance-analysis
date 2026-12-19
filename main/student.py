class Student:
    def __init__(self, name, department, math, science, english, attendance, study_hours):
        self.name = name
        self.department = department
        self.math = math
        self.science = science
        self.english = english
        self.attendance = attendance
        self.study_hours = study_hours

    def average(self):
        return (self.math + self.science + self.english) / 3

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        return "D"

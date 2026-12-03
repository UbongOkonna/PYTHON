class Student:
    def __init__(self, name, age, gender, course, school):
        self.name = name
        self.age = age
        self.gender = gender
        self.course = course
        self.school = school

    def display_info(self):
        return f"{self.name} is {self.age} years old and a { self.gender} studing {self.course} at { self.school} "

Student1 = Student("Gabriel", "20", "male", "python", "mita")
Student2 = Student("Sarah", "21", "female", "java", "mita")
Student3 = Student("David", "22", "male", "django", "mita")

print(Student1.display_info())
print(Student2.display_info())
print(Student3.display_info())


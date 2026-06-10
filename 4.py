class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer,
                      Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def average_grade(self):
        grades = []
        for course_grades in self.grades.values():
            grades.extend(course_grades)
        if len(grades) == 0:
            return 0
        else:
            return sum(grades) / len(grades)

    def __str__(self):
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за домашние задания: {self.average_grade():.1f}\n'
            f'Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n'
            f'Завершенные курсы: {', '.join(self.finished_courses)}')

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.average_grade() == other.average_grade()

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.average_grade() < other.average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        grades = []
        for course_grades in self.grades.values():
            grades.extend(course_grades)
        if len(grades) == 0:
            return 0
        else:
            return sum(grades) / len(grades)

    def __str__(self):
        return f'Имя: {self.name} \nФамилия: {self.surname} \nСредняя оценка за лекции: {self.average_grade():1f}\n'

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() < other.average_grade()

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() == other.average_grade()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f'Имя: {self.name} \nФамилия: {self.surname}\n'

def average_students_grade(students, course):
        grades = []
        for student in students:
            if course in student.grades:
                grades.extend(student.grades[course])
        if len(grades) == 0:
            return 0
        return sum(grades) / len(grades)

def average_lecturers_grade(lecturers, course):
        grades = []
        for lecturer in lecturers:
            if course in lecturer.grades:
                grades.extend(lecturer.grades[course])
        if len(grades) == 0:
            return 0
        return sum(grades) / len(grades)


# Студенты
student1 = Student('Ruoy', 'Eman', 'М')
student2 = Student('Olga', 'Alekhina', 'Ж')

student1.courses_in_progress += ['Python']
student2.courses_in_progress += ['Python']

# Лекторы
lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Сергей', 'Сергеев')

lecturer1.courses_attached += ['Python']
lecturer2.courses_attached += ['Python']

# Проверяющие
reviewer1 = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Анна', 'Сидорова')

reviewer1.courses_attached += ['Python']
reviewer2.courses_attached += ['Python']

# Выставление оценок проверяющими
reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student1, 'Python', 9)

reviewer2.rate_hw(student2, 'Python', 8)
reviewer2.rate_hw(student2, 'Python', 10)

# Выставление оценок студентами
student1.rate_lecture(lecturer1, 'Python', 9)
student2.rate_lecture(lecturer1, 'Python', 10)

student1.rate_lecture(lecturer2, 'Python', 8)
student2.rate_lecture(lecturer2, 'Python', 9)

# __str__
print(student1)
print()

print(student2)
print()

print(lecturer1)
print()

print(lecturer2)
print()

print(reviewer1)
print()

print(reviewer2)

# Сравнения
print(student1 < student2)
print(student1 > student2)
print(student1 == student2)
print(lecturer1 < lecturer2)
print(lecturer1 > lecturer2)
print(reviewer1 == reviewer2)

# Подсчет средних оценок по курсу
students = [student1, student2]
lecturers = [lecturer1, lecturer2]

print(average_students_grade(students, 'Python'))
print(average_lecturers_grade(lecturers, 'Python'))
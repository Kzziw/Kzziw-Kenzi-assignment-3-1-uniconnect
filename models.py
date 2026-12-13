from abc import ABC, abstractmethod


class User(ABC):
    def __init__(self, user_id, name):
        if not user_id or not name.strip():
            raise ValueError('ID and name are required.')
        self.__id = user_id
        self.__name = name

    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @abstractmethod
    def display_info(self):
        pass


class Student(User):
    def display_info(self):
        return f'Student {self.id}: {self.name}'


class Professor(User):
    def display_info(self):
        return f'Professor {self.id}: {self.name}'


class Course:
    def __init__(self, course_id, title, professor, credits=5, capacity=30):
        if not course_id or not title.strip() or not isinstance(professor, Professor):
            raise ValueError('A valid ID, title and professor are required.')
        self.id = course_id
        self.title = title
        if credits <= 0 or capacity <= 0:
            raise ValueError("Credits and capacity must be positive.")
        self.professor = professor
        self.credits = credits
        self.capacity = capacity


class Enrollment:
    def __init__(self, student, course):
        if not isinstance(student, Student) or not isinstance(course, Course):
            raise ValueError('A student and course are required.')
        self.__student = student
        self.__course = course
        self.__grade = None

    @property
    def id(self):
        return (self.student.id, self.course.id)

    @property
    def student(self):
        return self.__student

    @property
    def course(self):
        return self.__course

    @property
    def grade(self):
        return self.__grade

    @staticmethod
    def is_valid_grade(grade):
        return grade in (2, 3, 3.5, 4, 4.5, 5)

    def set_grade(self, grade):
        if not self.is_valid_grade(grade):
            raise ValueError('Invalid grade.')
        self.__grade = grade


class Assignment:
    def __init__(self, assignment_id, course, title, deadline):
        from datetime import date
        if not assignment_id or not title.strip():
            raise ValueError('ID and title are required.')
        self.id = assignment_id
        self.course = course
        self.title = title
        self.deadline = date.fromisoformat(deadline)
        self.submissions = set()

    def submit(self, student, manager):
        if not any(e.student is student and e.course is self.course for e in manager.enrollments):
            raise ValueError('Student must be enrolled.')
        self.submissions.add(student.id)

from functools import singledispatchmethod
from models import User, Professor, Student, Course, Enrollment


class UniversityManager:
    def __init__(self):
        self.__users = {}
        self.__courses = {}
        self.__enrollments = {}

    def add_user(self, user):
        if not isinstance(user, User) or user.id in self.__users:
            raise ValueError('Invalid or duplicate user.')
        self.__users[user.id] = user

    def add_course(self, course):
        if not isinstance(course, Course) or course.id in self.__courses:
            raise ValueError('Invalid or duplicate course.')
        if self.__users.get(course.professor.id) is not course.professor:
            raise ValueError('Professor must be registered.')
        self.__courses[course.id] = course

    @singledispatchmethod
    def enroll(self, student_id, course_id):
        raise TypeError("Expected a student ID or Student object.")

    @enroll.register
    def _(self, student_id: str, course_id):
        student = self.__users.get(student_id)
        course = self.__courses.get(course_id)
        if not isinstance(student, Student) or course is None:
            raise ValueError('Unknown student or course.')
        key = (student_id, course_id)
        if key in self.__enrollments:
            raise ValueError('Student is already enrolled.')
        if sum(e.course.id == course_id for e in self.enrollments) >= course.capacity:
            raise ValueError("Course is full.")
        enrollment = Enrollment(student, course)
        self.__enrollments[key] = enrollment
        return enrollment

    @enroll.register
    def _(self, student: Student, course_id):
        if self.__users.get(student.id) is not student:
            raise ValueError("Student must be registered.")
        return self.enroll(student.id, course_id)

    def assign_grade(self, student_id, course_id, grade):
        enrollment = self.__enrollments.get((student_id, course_id))
        if enrollment is None:
            raise ValueError('Enrollment not found.')
        enrollment.set_grade(grade)

    def show_users(self):
        for user in self.__users.values():
            print(user.display_info())

    def show_courses(self):
        for course in self.__courses.values():
            print(f'{course.id}: {course.title} - {course.professor.name}')

    def show_enrollments(self):
        for enrollment in self.__enrollments.values():
            grade = enrollment.grade if enrollment.grade is not None else 'Not graded'
            print(f'{enrollment.student.name} | {enrollment.course.title} | {grade}')

    @property
    def users(self):
        return tuple(self.__users.values())

    @property
    def courses(self):
        return tuple(self.__courses.values())

    @property
    def enrollments(self):
        return tuple(self.__enrollments.values())

    def withdraw(self, student_id, course_id):
        if (student_id, course_id) not in self.__enrollments:
            raise ValueError('Enrollment not found.')
        del self.__enrollments[student_id, course_id]

    def average(self, student_id):
        grades = [e.grade for e in self.enrollments if e.student.id == student_id and e.grade is not None]
        return sum(grades) / len(grades) if grades else None

    def earned_credits(self, student_id):
        return sum(e.course.credits for e in self.enrollments if e.student.id == student_id and e.grade is not None and e.grade >= 3)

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

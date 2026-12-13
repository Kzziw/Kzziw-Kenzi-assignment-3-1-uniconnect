from models import Student, Professor, Course, Enrollment
from university import UniversityManager


def main():
    university = UniversityManager()
    professor = Professor('P001', 'Popławski Jakub')
    university.add_user(professor)
    university.add_user(Student('S001', 'Kenzi Benyettou'))
    student = Student('S002', 'Mickal Ruski')
    university.add_user(student)
    university.add_user(Student('S003', 'Ahmed Zabana'))
    university.add_course(Course('C001', 'Programming Fundamentals', professor))
    university.enroll('S001', 'C001')
    university.assign_grade('S001', 'C001', 4.5)
    university.enroll(student, 'C001')
    university.enroll('S003', 'C001')

    print('=== UniConnect ===')
    print('\nUsers:')
    university.show_users()
    print('\nCourses:')
    university.show_courses()
    print('\nEnrollments:')
    university.show_enrollments()
    print('\nStatic method example:')
    print(Enrollment.is_valid_grade(4.5))
    print(Enrollment.is_valid_grade(9))
    print('\nValidation example:')
    try:
        university.assign_grade('S001', 'C001', 9)
    except ValueError as error:
        print(error)


if __name__ == '__main__':
    main()

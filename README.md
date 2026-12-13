# UniConnect — Assignment 3.1

Student: Kenzi Benyettou

A desktop university management MVP in Python. It demonstrates the requested OOP concepts through student registration, courses, enrollments, grades, assignments and deadline notifications. Sample records are illustrative.

## Run

Install Python 3.9+ with Tkinter (on Ubuntu, install python3-tk), then run `python main.py`. SQLite is included with Python. Data is saved locally in uniconnect.db. No external Python packages are needed.

## OOP model

| Class | Responsibility |
|---|---|
| User | Abstract identity and display_info contract |
| Student, Professor | Specialized user roles with different display_info implementations |
| Course | Professor association, title, credits and capacity |
| Enrollment | Links student and course, protects and validates grade |
| Assignment | Course deadline and submission tracking |
| UniversityManager | Collections, registration, enrollment and academic calculations |
| Storage | SQLite persistence |
| App | Graphical interface |

Inheritance and abstraction are implemented in User and its subclasses. Polymorphism is demonstrated by calling display_info on users of different types. Enrollment.is_valid_grade is a static method called by set_grade. UniversityManager.enroll uses singledispatchmethod to accept either a string ID or a Student object (Python runtime type dispatch, not compile-time overloading). Both variants are available in the interface. Encapsulation protects user identity and enrollment grades. Course references Professor; Enrollment references Student and Course; the manager aggregates collections of objects.

## UML class diagram

```mermaid
classDiagram
    class User {
        <<abstract>>
        +id
        +name
        +display_info()
    }
    class Student {
        +display_info()
    }
    class Professor {
        +display_info()
    }
    class Course {
        +id
        +title
        +credits
        +capacity
    }
    class Enrollment {
        +grade
        +set_grade(grade)
        +is_valid_grade(grade)$
    }
    class Assignment {
        +deadline
        +submissions
        +submit(student, manager)
    }
    class UniversityManager {
        +add_user(user)
        +add_course(course)
        +enroll(student, course_id)
        +assign_grade(student_id, course_id, grade)
        +withdraw(student_id, course_id)
        +average(student_id)
    }
    class Storage {
        +save(manager, assignments)
        +load()
    }
    class App {
        +show(page)
    }
    User <|-- Student
    User <|-- Professor
    Course --> Professor
    Enrollment --> Student
    Enrollment --> Course
    Assignment --> Course
    UniversityManager o-- User
    UniversityManager o-- Course
    UniversityManager o-- Enrollment
    App --> Storage
    App --> UniversityManager
    App o-- Assignment
    Storage ..> UniversityManager
```

The diagram shows the main class relationships and selected methods, rather than every implementation detail.

## Interface screenshots

The following screenshots show the desktop interface with demonstration records.

### Dashboard

Academic overview and statistics.

![Dashboard](screenshots/dashboard.png)

### Students

Student registration and search.

![Students](screenshots/students.png)

### Courses

Course management.

![Courses](screenshots/courses.png)

### Grades

Grade management.

![Grades](screenshots/grades.png)

## Demonstration

Open Students to add a student, Courses to add a course, Enrollments to register using either overload, and Grades to enter a valid grade. Duplicate enrollments, invalid grades and full courses are rejected. Dashboard displays average grades and earned credits. Assignments supports deadline creation and recording submissions; Notifications displays deadline status. Changes persist across restarts.

## MVP limitations

Local single-user application; no authentication, network access, file submissions or automatic push notifications. Student and professor records can be added and searched, not edited or deleted. SQLite stores a serialized model snapshot.

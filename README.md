# Assignment 3.1: UniConnect – University Management System

**Student:** Kenzi Benyettou  
**Course:** Programming Fundamentals  
**Language:** Python

## Application description

UniConnect is a simple console-based university management system. It registers students and professors, creates courses, enrolls students and assigns grades. The sample run uses demonstration data. Data is stored in memory and is not saved after the program exits.

## Classes

| Class | Responsibility | Key properties | Key methods |
| --- | --- | --- | --- |
| User | Abstract model for university users | id, name | display_info() |
| Student | Represents a student | inherited id, name | display_info() |
| Professor | Represents a professor | inherited id, name | display_info() |
| Course | Represents a course taught by a professor | id, title, professor | constructor |
| Enrollment | Links a student to a course and stores a grade | id, student, course, grade | set_grade() |
| UniversityManager | Coordinates registration and academic operations | private user, course and enrollment collections | add_user(), add_course(), enroll(), assign_grade(), show_users(), show_courses(), show_enrollments() |

## Relationships between classes

- Inheritance: Student and Professor are specialized types of User.
- Association: Course holds a reference to a Professor supplied through its constructor.
- Aggregation: UniversityManager stores collections of independently created User and Course objects.
- Composition: UniversityManager creates and maintains Enrollment records for its own registration operations.
- Many-to-many relationship: Enrollment connects Student and Course objects. Each enrollment has a composite identifier consisting of the student ID and course ID.
- Method parameters: add_user() and add_course() receive objects, while enroll() uses identifiers to find registered objects.

## Four OOP principles

1. Encapsulation: User stores its ID and name in private attributes exposed through read-only properties. Enrollment protects its grade and validates changes through set_grade(). UniversityManager keeps its collections private and rejects duplicate registrations.
2. Inheritance: Student and Professor inherit common properties and the constructor from User because both are university users.
3. Polymorphism: UniversityManager.show_users() invokes display_info() on different User objects. Student and Professor provide different implementations.
4. Abstraction: User uses ABC and abstractmethod to define the display_info() contract that specialized classes must implement.

## Static methods and method overloading

`Enrollment.is_valid_grade(grade)` is a static method that validates a grade without requiring an instance. It is also used by `set_grade()`.

`UniversityManager.enroll()` uses `functools.singledispatchmethod` to provide two implementations: one accepts a string student ID and another accepts a registered Student object. Python uses runtime type dispatch rather than C#-style compile-time overloads. Both forms are demonstrated in main.py.

## Design decisions

Constructors initialize required data and reject invalid values. User and Course identifiers are checked for duplicates during registration. Enrollment uses a composite identifier to prevent duplicate enrollment. Each class has a separate responsibility: user identity, user specialization, course information, enrollment state or coordination of university operations. Grades follow a simplified Polish grading scale from 2 to 5.

## How to run

Requires Python 3.8 or newer. No external packages are needed.

```bash
python main.py
```

## Sample output

```text
=== UniConnect ===

Users:
Professor P001: Popławski Jakub
Student S001: Kenzi Benyettou
Student S002: Mickal Ruski
Student S003: Ahmed Zabana

Courses:
C001: Programming Fundamentals - Popławski Jakub

Enrollments:
Kenzi Benyettou | Programming Fundamentals | 4.5
Mickal Ruski | Programming Fundamentals | Not graded
Ahmed Zabana | Programming Fundamentals | Not graded

Static method example:
True
False

Validation example:
Invalid grade.
```


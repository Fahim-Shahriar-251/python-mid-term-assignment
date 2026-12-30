# Student Management System

A simple, menu-driven Student Management System built with Python using Object-Oriented Programming (OOP) concepts. This project allows users to view student information, enroll students, and drop students through an interactive command-line interface.

## Features

- **View All Students:** Display the information of all registered students.
- **Enroll Student:** Enroll a student using their unique student ID.
- **Drop Student:** Change a student's enrollment status to inactive.
- **Enrollment Validation:** Prevent enrolling an already-enrolled student or dropping a student who is not currently enrolled.
- **Student ID Validation:** Handle invalid student IDs.
- **Automatic Student Registration:** Automatically add newly created student objects to the student database.

## OOP Concepts Implemented

This project demonstrates the following Python OOP concepts:

- **Classes and Objects:** Implemented using `Student` and `StudentDatabase` classes.
- **Encapsulation:** Used private attributes (`__student_id`, `__name`, `__department`, `__is_enrolled`) to protect student information.
- **Constructor (`__init__`):** Initializes student objects and automatically registers them in the database.
- **Class Attributes:** Used `student_list` to maintain a shared collection of student objects.
- **Class Methods:** Implemented `add_student()` to manage student registration.
- **Instance Methods:** Implemented methods for enrolling, dropping, and viewing student information.
- **Property Decorator (`@property`):** Provides controlled access to the private student ID.
- **Type Hinting:** Used type annotations to indicate that `student_list` stores `Student` objects.

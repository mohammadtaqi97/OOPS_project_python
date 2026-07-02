# OOPS_project_python
# Employee Management System

## Project Overview
The Employee Management System is a menu-driven Python application developed using Object-Oriented Programming (OOP) concepts. It allows users to create and manage Person, Employee, Manager, and Developer objects.

## Objectives
- Implement Object-Oriented Programming in Python.
- Demonstrate Inheritance and Encapsulation.
- Use Constructor and Destructor.
- Implement Method Overriding.
- Use Getter and Setter methods.
- Create a menu-driven application.

## OOP Concepts Used

### 1. Classes and Objects
- Person
- Employee
- Manager
- Developer

### 2. Inheritance
- Employee inherits from Person.
- Manager inherits from Employee.
- Developer inherits from Employee.

### 3. Encapsulation
Private data members:
- Employee ID
- Salary

These are accessed using Getter and Setter methods.

### 4. Constructor
Every class uses the `__init__()` constructor to initialize object data.

### 5. Destructor
Employee class uses the `__del__()` destructor.

### 6. Method Overriding
The `display()` method is overridden in the Manager and Developer classes.

### 7. super()
The `super()` function is used to call the parent class constructor.

---

# Features

- Create Person
- Create Employee
- Create Manager
- Create Developer
- Display Details
- Exit Program

---

# Sample Output

```text
=====Welcome to Employee Management system=====
--- Python OOP Project : Employement Management System ---

Choose an option:
1. Create a Person
2. Create a Employee
3. Create a Manager
4. Create a Developer
5. Show details
6. Exit

Enter choice: 1

Enter Name: Ali
Enter Age: 20

Person Created Successfully.
```

```text
Enter choice: 2

Employee Details:
Enter Name: Ahmed
Enter Age: 25
Enter Employee ID: 101
Enter Salary: 50000

Employee Created Successfully.
```

```text
Enter choice: 3

Manager Details:
Enter Name: Hassan
Enter Age: 35
Enter Manager ID: 201
Enter Salary: 80000
Enter Department: Sales

Manager Created Successfully.
```

```text
Enter choice: 4

Developers Details:
Enter Name: Taqi
Enter Age: 22
Enter Developer ID: 301
Enter Salary: 60000
Enter language: Python

Developer Created Successfully.
```

```text
Enter choice: 5

Choose Details to show:
1. Person Details
2. Employee Details
3. Manager Details
4. Developer Details

Enter your choice: 3

Employee Details
Name: Hassan
Age: 35
Employee ID: 201
Salary: 80000
Department: Sales
```

```text
Enter choice: 5

Choose Details to show:
1. Person Details
2. Employee Details
3. Manager Details
4. Developer Details

Enter your choice: 4

Developer Details:
Name: Taqi
Age: 22
Employee ID: 301
Salary: 60000
Programming Language: Python
```

```text
Enter choice: 6

Exiting the System
GoodBye!

Employee object destroyed
Employee object destroyed
Employee object destroyed
```

---

# Conclusion

This project successfully demonstrates the implementation of Object-Oriented Programming concepts such as Classes, Objects, Inheritance, Encapsulation, Constructors, Destructors, Method Overriding, Getter and Setter methods, and the use of `super()` in Python through a menu-driven Employee Management System.

https://github.com/user-attachments/assets/9de30269-f15f-48ff-bc64-006c53392170


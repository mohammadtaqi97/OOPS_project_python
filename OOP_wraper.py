print("=====Welcome to Employee Management system=====")

class Person:
    def __init__(self,name="",age=()):
        self.name = name
        self.age = age
    def display(self):
        print("Person Details")
        print("Name: ",self.name)
        print("Age: ",self.age)

class Employee(Person):
    def __init__(self,emp_id=(),name="",age=(),salary=()):
        self.name = name
        self.age = age
        self.__emp_id = emp_id
        self.__salary = salary
    def get_emp_id(self):
        return self.__emp_id
    def get_salary(self):
        return self.__salary
    
    def set_emp_id(self,emp_id):
        self.__emp_id = emp_id
    def set_salary(self,salary):
        self.__salary = salary

    def display(self):
        print("Employee Details")
        print("Name: ",self.name)
        print("Age: ",self.age)
        print("Employee ID: ",self.__emp_id)
        print("Salary: ",self.__salary)

    def __del__(self):
        print("Employee object destroyed")


class Manager(Employee):
    def __init__(self,emp_id,name,age,salary,department):
        super().__init__(emp_id,name,age,salary)
        self.department = department

    def display(self):
        super().display()
        print("Department: ",self.department)

class Developer(Employee):
    def __init__(self, emp_id="", name="", age=(), salary=(),language=""):
        super().__init__(emp_id, name, age, salary)
        self.language = language

    def display(self):
        print("Developer Details:")
        print("Name: ",self.name)
        print("Age: ",self.age)
        print("Employee ID: ",self.get_emp_id())
        print("Salary: ",self.get_salary())
        print("Programming Language: ",self.language)

person_obj = None
employee_obj = None
manager_obj = None
developer_obj = None

print("--- Python OOP Project : Employement Management System ---")
while True:
    print("Choose an option: ")
    print("1. Create a Person")
    print("2. Create a Employee")
    print("3. Create a Manager")
    print("4. Create a Developer")
    print("5. Show details")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        person_obj = Person(name,age)
        print("Person Created Successfully.")

    elif choice == 2:
        print("Employee Details: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        emp_id = int(input("Enter Employee ID: "))
        salary = int(input("Enter Salary: "))
        employee_obj = Employee(emp_id, name, age, salary)
        print("Employee Created Successfully.")

    elif choice == 3:
        print("Manager Details: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age:"))
        emp_id = int(input("Enter Manager ID: "))
        salary = int(input("Enter Salary: "))
        department = input("Enter Department: ")
        manager_obj = Manager(emp_id, name, age, salary,department)
        print("Manager Created Successfully.")

    elif choice == 4:
        print("Developers Details: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age:"))
        emp_id = int(input("Enter Developer ID: "))
        salary = int(input("Enter Salary: "))
        language = input("Enter language: ")
        developer_obj = Developer(emp_id, name, age, salary,language)
        print("Developer Created Successfully")

    elif choice == 5:
        print("Choose Details to show: ")
        print("1. Person Details")
        print("2. Employee Details")
        print("3. Manager Details")
        print("4. Developer Details")

        choose = int(input("Enter your choice: "))

        if choose == 1:
            if person_obj:
                person_obj.display()
            else:
                print("No Person Found!")

        elif choose == 2:
            if employee_obj:
                employee_obj.display()
            else:
                print("No Employee Found")

        elif choose == 3:
            if manager_obj:
                manager_obj.display()
            else:
                print("No Manager Found")

        elif choose == 4:
            if developer_obj:
                developer_obj.display()
            else:
                print("No Developer Found")
        else:
            print("Please Enter number 1 to 4") 


    elif choice == 6:
        print("Exiting the System\nGoodBye!")
        break

    else:
        print("Invalid choice!")
        print("Please Enter number 1 to 6")
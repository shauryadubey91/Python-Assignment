# Name: SAURYA DUBEY
# Roll Number: RU-25-11318
# Unit: 3
# Question Number: 3.2
# Program Name:  University Employee & Payroll System


# Base Class
class Employee:

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


# Full Time Employee
class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, department,
                 base_salary, hra, da, bonus):

        super().__init__(emp_id, name, department, base_salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):

        return self.base_salary + self.hra + self.da + self.bonus


# Part Time Employee
class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, department,
                 hourly_rate, hours_worked):

        super().__init__(emp_id, name, department, 0)

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):

        return self.hourly_rate * self.hours_worked


# Intern Employee
class Intern(Employee):

    def __init__(self, emp_id, name, department,
                 stipend, attendance):

        super().__init__(emp_id, name, department, 0)

        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):

        return self.stipend * (self.attendance / 100)


# Main Program

employees = []

while True:

    print("\n===== UNIVERSITY PAYROLL SYSTEM =====")
    print("1. Add Full Time Employee")
    print("2. Add Part Time Employee")
    print("3. Add Intern")
    print("4. Generate Payroll Report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":

            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Name: ")
            dept = input("Enter Department: ")

            salary = float(input("Enter Base Salary: "))
            hra = float(input("Enter HRA: "))
            da = float(input("Enter DA: "))
            bonus = float(input("Enter Bonus: "))

            emp = FullTimeEmployee(
                emp_id, name, dept, salary, hra, da, bonus
            )

            employees.append(emp)

            print("Full Time Employee Added!")

        elif choice == "2":

            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Name: ")
            dept = input("Enter Department: ")

            rate = float(input("Enter Hourly Rate: "))
            hours = float(input("Enter Hours Worked: "))

            emp = PartTimeEmployee(
                emp_id, name, dept, rate, hours
            )

            employees.append(emp)

            print("Part Time Employee Added!")

        elif choice == "3":

            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Name: ")
            dept = input("Enter Department: ")

            stipend = float(input("Enter Fixed Stipend: "))
            attendance = float(input("Enter Attendance Percentage: "))

            if not 0 <= attendance <= 100:
                print("Invalid Attendance!")
                continue

            emp = Intern(
                emp_id, name, dept, stipend, attendance
            )

            employees.append(emp)

            print("Intern Added!")

        elif choice == "4":

            total = 0

            print("\n========== MONTHLY PAYROLL REPORT ==========")

            if not employees:
                print("No Employees Found!")
                continue

            for emp in employees:

                emp.display_info()

                salary = emp.calculate_salary()

                print("Monthly Salary:", salary)
                print("--------------------------------")

                total += salary

            print("Total Payroll Expenditure:", total)

        elif choice == "5":

            print("Thank You!")
            break

        else:
            print("Invalid Choice!")

    except ValueError:
        print("Please Enter Valid Numeric Values!")
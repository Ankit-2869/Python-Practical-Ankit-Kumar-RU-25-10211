# Name: Ankit Kumar
# ERP: RU-25-10211
# Unit: 3 | Question Number: 3.2
# University Employee and Payroll System
import math


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f'{self.emp_id:<8} {self.name:<18} {self.department:<16} '
              f'{type(self).__name__:<20} {self.calculate_salary():>12,.2f}')


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor


def read_nonnegative(prompt):
    value = float(input(prompt))
    if not math.isfinite(value) or value < 0:
        raise ValueError('Enter a finite, non-negative number.')
    return value


def add_employee(employees, choice):
    emp_id = input('Employee ID: ').strip()
    name = input('Employee name: ').strip()
    department = input('Department: ').strip()
    if not all((emp_id, name, department)):
        raise ValueError('ID, name and department cannot be empty.')
    if any(employee.emp_id == emp_id for employee in employees):
        raise ValueError('Employee ID already exists.')
    if choice == '1':
        base = read_nonnegative('Base monthly salary: ')
        hra = read_nonnegative('HRA amount: ')
        da = read_nonnegative('DA amount: ')
        bonus = read_nonnegative('Bonus amount: ')
        employee = FullTimeEmployee(emp_id, name, department, base, hra, da, bonus)
    elif choice == '2':
        rate = read_nonnegative('Hourly rate: ')
        hours = read_nonnegative('Hours worked this month: ')
        employee = PartTimeEmployee(emp_id, name, department, rate, hours)
    else:
        stipend = read_nonnegative('Fixed monthly stipend: ')
        attendance = read_nonnegative('Attendance percentage (0 to 100): ')
        if attendance > 100:
            raise ValueError('Attendance cannot exceed 100%.')
        employee = Intern(emp_id, name, department, stipend, attendance / 100)
    if not math.isfinite(employee.calculate_salary()):
        raise ValueError('Calculated salary is too large.')
    employees.append(employee)
    print('Employee added.')


def show_payroll(employees):
    if not employees:
        print('No employees in the payroll yet.')
        return
    print('\nMonthly Payroll Report (INR)')
    print(f"{'ID':<8} {'Name':<18} {'Department':<16} {'Type':<20} {'Salary':>12}")
    print('-' * 78)
    total = 0.0
    for employee in employees:
        # Every employee uses its own overridden salary calculation.
        employee.display_info()
        total += employee.calculate_salary()
    print(f'Total monthly expenditure: INR {total:,.2f}')


def main():
    employees = []
    while True:
        print('\n1. Add full-time employee\n2. Add part-time employee\n3. Add intern')
        print('4. Show monthly payroll\n0. Exit')
        choice = input('Choose an option: ').strip()
        if choice == '0':
            break
        try:
            if choice in ('1', '2', '3'):
                add_employee(employees, choice)
            elif choice == '4':
                show_payroll(employees)
            else:
                print('Invalid option.')
        except ValueError as error:
            print('Error:', error)


if __name__ == '__main__':
    main()

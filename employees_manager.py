from employee import Employee
from copy import deepcopy
import math

class EmployeesManager:
    def __init__(self):
        self.employees_list = []

    def load_sample_data(self):
        self.add_employee("Ahmed", 25, 1800)
        self.add_employee("Sami", 30, 2200)
        self.add_employee("Yassine", 28, 2000)
        self.add_employee("Mariam", 35, 3000)

    def _search_employee_by_name(self, name):
        for idx, employee in enumerate(self.employees_list):
            if employee.name.lower() == name.lower():
                return idx
        return -1

    def add_employee(self, name, age, salary):
        name = name.strip()

        if not name or not isinstance(age, int) or age < 0:
            return False

        if not math.isfinite(salary) or salary < 0:
            return False

        if self._search_employee_by_name(name) != -1:
            return False

        employee = Employee(name, age, salary)
        self.employees_list.append(employee)
        return True

    def list_all_employees(self):
        return deepcopy(self.employees_list)

    def delete_employees(self, age_from, age_to):
        initial_size = len(self.employees_list)

        self.employees_list = [
            employee for employee in self.employees_list
            if employee.age < age_from or employee.age > age_to
        ]

        return initial_size - len(self.employees_list)

    def update_salary(self, name, new_salary):
        if not math.isfinite(new_salary) or new_salary < 0:
            return False

        idx = self._search_employee_by_name(name.strip())

        if idx == -1:
            return False

        self.employees_list[idx].salary = new_salary
        return True

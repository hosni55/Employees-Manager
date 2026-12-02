import math

class FrontendManager:
    def __init__(self, manager):
        self.employee_manager = manager

    @staticmethod
    def display_menu():
        menu = [
            'Program Options:',
            '\t1) Add a new employee',
            '\t2) List all employees',
            '\t3) Delete by age range',
            '\t4) Update salary given a name',
            '\t5) End the program'
        ]

        print("\n".join(menu))
        return FrontendManager._read_integer(
            'Enter your choice (from 1 to 5): '
        )

    @staticmethod
    def _read_number(message):
        while True:
            try:
                number = float(input(message))

                if math.isfinite(number) and number >= 0:
                    return number

                print("Invalid input! Please enter a non-negative number.")

            except ValueError:
                print("Invalid input! Please enter a number.")

    @staticmethod
    def _read_integer(message):
        while True:
            try:
                number = int(input(message))

                if number >= 0:
                    return number

                print("Invalid input! Please enter a non-negative integer.")

            except ValueError:
                print("Invalid input! Please enter an integer.")

    @staticmethod
    def _input_employee_data():
        print('Enter employee data:')

        while True:
            name = input('Enter the name: ').strip()

            if name:
                break

            print("Name cannot be empty!")

        age = FrontendManager._read_integer('Enter the age: ')
        salary = FrontendManager._read_number('Enter the salary: ')

        return name, age, salary

    @staticmethod
    def display_all_employees(iterable):
        for employee in iterable:
            print('\t', employee)

    @staticmethod
    def _read_employee_to_update():
        name = input('Enter name: ').strip()
        new_salary = FrontendManager._read_number(
            'Enter new salary: '
        )

        return name, new_salary

    @staticmethod
    def _get_range_to_remove():
        while True:
            age_from = FrontendManager._read_number('Enter age from: ')
            age_to = FrontendManager._read_number('Enter age to: ')

            if age_from <= age_to:
                return age_from, age_to

            print('Invalid range! Age from must be smaller than age to.')

    def handle_user_choice(self):
        while True:
            choice = self.display_menu()

            while choice not in range(1, 6):
                print('Invalid choice! Please choose between 1 and 5.')
                choice = self.display_menu()

            if choice == 1:
                name, age, salary = self._input_employee_data()

                added = self.employee_manager.add_employee(
                    name, age, salary
                )

                if added:
                    print('Employee added successfully.')
                else:
                    print('Employee already exists or data is invalid!')

            elif choice == 2:
                employees = self.employee_manager.list_all_employees()

                if not employees:
                    print('There are no employees!')
                else:
                    print('\nList of employees:')
                    self.display_all_employees(employees)

            elif choice == 3:
                age_from, age_to = self._get_range_to_remove()

                deleted = self.employee_manager.delete_employees(
                    age_from, age_to
                )

                print(f'{deleted} employee(s) deleted.')

            elif choice == 4:
                name, new_salary = self._read_employee_to_update()

                updated = self.employee_manager.update_salary(
                    name, new_salary
                )

                if updated:
                    print('Updated successfully.')
                else:
                    print('Employee not found or invalid salary!')

            elif choice == 5:
                print('Goodbye!')
                break

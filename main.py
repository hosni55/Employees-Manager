from employees_manager import EmployeesManager
from frontend_manager import FrontendManager


def main():
    employee_manager = EmployeesManager()

    # Load sample employees for testing purposes.
    employee_manager.load_sample_data()

    frontend_manager = FrontendManager(employee_manager)
    frontend_manager.handle_user_choice()


if __name__ == "__main__":
    main()
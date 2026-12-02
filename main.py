from employees_manager import EmployeesManager
from frontend_manager import FrontendManager





if __name__ == "__main__":
    employee_manager = EmployeesManager()
    #ToDo : comment this
    employee_manager.load_sample_data()

    frontend_manager = FrontendManager(employee_manager)
    frontend_manager.handle_user_choice()

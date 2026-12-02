class Employee:
    def __init__(self, name: str, age: int, salary: float):
        self.name = name
        self.age = age
        self.salary = salary

    def __str__(self) -> str:
        return (f'Employee: {self.name} has '
                f'{self.age} years and salary {self.salary}')

    def __repr__(self) -> str:
        return f"Employee('{self.name}', {self.age}, {self.salary})"
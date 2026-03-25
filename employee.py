class Employee:
    def __init__(self, name, emp_id, salary, department):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary
        self.department = department

    def get_details(self):
        return f"{self.name}, {self.emp_id}, {self.department}, {self.salary}"


class Manager(Employee):
    def __init__(self, name, emp_id, salary, department, team_size):
        super().__init__(name, emp_id, salary, department)
        self.team_size = team_size


class Intern(Employee):
    def __init__(self, name, emp_id, salary, department, mentor):
        super().__init__(name, emp_id, salary, department)
        self.mentor = mentor


employees = [
    Manager("A", 1, 50000, "IT", 5),
    Intern("B", 2, 20000, "HR", "A"),
    Employee("C", 3, 30000, "Finance")
]

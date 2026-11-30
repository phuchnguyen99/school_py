
from Department import Department

class Employee():
    def __init__(self, first_name, last_name, employee_number, department : Department, title):
        self.first_name = first_name,
        self.last_name = last_name,
        self.employee_number = employee_number,
        self.department = department.name,
        self.title = title
        
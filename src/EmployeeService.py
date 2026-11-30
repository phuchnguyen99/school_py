from database import EmployeeEntity
from Employee import Employee, Department
import uuid

from employee_model import EmployeeModel


async def prepareEmployeeService() -> bool:
    print("load employee service ")
    return True

def convertEmployeeModelToEmployee(employeeModel: EmployeeModel) -> Employee:
    if employeeModel.department == "professor":
        employee = Employee(employeeModel.first_name, employeeModel.last_name, 
                        uuid.uuid4, Department.FACULTY, employeeModel.title)
        return employee
    elif employeeModel.department == "accountant":
        return Employee(employeeModel.first_name, employeeModel.last_name, uuid.uuid4,
                        Department.GENERAL_STAFF, employeeModel.title)
    return None

def convertEmployeeDTOToEmpoyeeEntity(employeeDTO: Employee) -> EmployeeEntity:
    return
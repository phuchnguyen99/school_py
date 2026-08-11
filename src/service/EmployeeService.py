from request.EmployeeModel import EmployeeModel
from model.Employee import Employee, Department
from uuid import uuid4


async def prepareEmployeeService() -> bool:
    print("load employee service ")
    return True

def convertEmployeeModelToEmployee(employeeModel: EmployeeModel) -> Employee:
    if employeeModel.department == "professor":
        return Employee(employeeModel.first_name, employeeModel.last_name, 
                        uuid4, Department.FACULTY, employeeModel.title)
    elif employeeModel.department == "accountant":
        return Employee(employeeModel.first_name, employeeModel.last_name, uuid4,
                        Department.GENERAL_STAFF, employeeModel.title)
    return None
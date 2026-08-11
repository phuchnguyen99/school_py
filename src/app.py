

from fastapi import FastAPI, HTTPException, Depends, Request, status
from request.EmployeeModel import EmployeeModel
from service.EmployeeService import convertEmployeeModelToEmployee, prepareEmployeeService
from starlette.exceptions import HTTPException as StarletteHttpException
from starlette.responses import JSONResponse


app = FastAPI()
employees: list[dict] = []

@app.post("/add_employee", 
          include_in_schema=True,
          status_code= status.HTTP_201_CREATED)

async def add_employee(employeeModel: EmployeeModel,
                       employeeServiceReady: bool = Depends(prepareEmployeeService)):
    if(employeeServiceReady):
        employeeModel = convertEmployeeModelToEmployee(employeeModel)
        employees.append(employeeModel)
    raise HTTPException(500, "service unavailable")

@app.exception_handler(StarletteHttpException)
async def generate_http_exception_handler(request: Request, exception: StarletteHttpException):
    message = (
        exception.detail if exception.detail
        else "An error occur."
    )
    return JSONResponse({"message": message}, status_code= exception.status_code)

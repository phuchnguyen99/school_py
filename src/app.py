

from typing import Annotated

from fastapi import FastAPI, HTTPException, Depends, Request, status
from fastapi.exceptions import RequestValidationError
from employee_model import EmployeeModel
from EmployeeService import convertEmployeeModelToEmployee, prepareEmployeeService
from starlette.exceptions import HTTPException as StarletteHttpException
from starlette.responses import JSONResponse
from database import Base, get_school_db, engine
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)
app = FastAPI()
employees = []

@app.post("/add_employee", 
          include_in_schema=True,
          status_code= status.HTTP_201_CREATED)

async def add_employee(employeeModel: EmployeeModel,
                       db: Annotated[Session, Depends(get_school_db)],
                       employeeServiceReady: bool = Depends(prepareEmployeeService)):
    if(employeeServiceReady):
        print("process employee model")
        employeeModel = convertEmployeeModelToEmployee(employeeModel)
        employees.append(employeeModel)
        ## todo: add employee to the database
        return employees
    raise HTTPException(500, "service unavailable")

@app.exception_handler(StarletteHttpException)
async def generate_http_exception_handler(request: Request, exception: StarletteHttpException):
    message = (
        exception.detail if exception.detail
        else "An error occur."
    )
    return JSONResponse({"message": message}, status_code= exception.status_code)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exception: RequestValidationError):
    print("request should come here if validation error")
    return JSONResponse(
        status_code= status.HTTP_422_UNPROCESSABLE_CONTENT,
        content = {"detail": "Validation error"}
    ) 

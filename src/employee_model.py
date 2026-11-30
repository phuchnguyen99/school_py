from pydantic import BaseModel, Field, EmailStr

class EmployeeModel(BaseModel):
    title: str
    first_name: str = Field(max_length = 10)
    last_name: str = Field(max_length = 10)
    department: str
    email: str = EmailStr

class TeacherModel():
    subject: str
from dataclasses import Field

from database import Base


class EmployeeBase(Base):
    firstName: str = Field(min_length=1, max_length=50)
    lastName: str = Field(min_length=1, max_length=50)
    title: str = Field(max_length=30)
    department: str


class EmployeeCreate(EmployeeBase):
    pass

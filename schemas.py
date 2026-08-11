# 1. BaseModel: Ye Pydantic ka main guard hai. Jo bhi class isse banegi, wo data ko strictly check karegi.
from pydantic import BaseModel
class EmployeeCreate(BaseModel):
    emp_name: str
    emp_age: int
    emp_city: str

class EmployeeResponse(BaseModel):
    id: int
    emp_name: str
    emp_age: int
    emp_city: str

    class Config:
        orm_mode = True


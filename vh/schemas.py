from pydantic import BaseModel, ConfigDict
from typing import Any 

class StudentCreate(BaseModel):
    full_name: str
    class_name: str
    email: str
    phone_number: int

class StudentUpdate(BaseModel):
    full_name: str
    class_name: str
    email: str
    phone_number: int

class StudentResponse(BaseModel):
    id: int
    full_name: str
    class_name: str
    email: str
    phone_number: int  

    model_config = ConfigDict(from_attributes=True)

class ApiResponse(BaseModel):
    success: bool
    message: str
    data: Any = None
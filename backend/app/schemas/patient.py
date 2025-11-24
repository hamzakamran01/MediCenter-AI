from pydantic import BaseModel, EmailStr
from typing import Optional
from uuid import UUID
from datetime import date

class PatientCreate(BaseModel):
    email: EmailStr
    password: str
    date_of_birth: Optional[date]
    gender: Optional[str]

class PatientResponse(BaseModel):
    id: UUID
    user_id: UUID
    date_of_birth: Optional[date]
    gender: Optional[str]

    class Config:
        from_attributes = True

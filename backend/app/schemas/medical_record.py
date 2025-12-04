from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import date, datetime

class MedicalRecordCreate(BaseModel):
    patient_id: UUID
    record_date: date
    diagnosis: str
    treatment: str
    notes: Optional[str] = None
    doctor_name: Optional[str] = None

class MedicalRecordResponse(BaseModel):
    id: UUID
    patient_id: UUID
    record_date: date
    diagnosis: str
    treatment: str
    notes: Optional[str]
    doctor_name: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


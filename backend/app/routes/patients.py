from fastapi import APIRouter, HTTPException
from app.schemas.patient import PatientCreate, PatientResponse
from app.services.patient_service import PatientService

router = APIRouter(prefix="/patients", tags=["patients"])

@router.post("/register", response_model=PatientResponse)
def register_patient(patient: PatientCreate):
    try:
        print("Patient has been created successfully")
        return PatientService.create_patient(patient)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

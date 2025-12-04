from fastapi import APIRouter, HTTPException, Query
from app.schemas.medical_record import MedicalRecordCreate, MedicalRecordResponse
from app.services.medical_record_service import MedicalRecordService
from uuid import UUID
from typing import Optional, List

router = APIRouter(prefix="/medical-records", tags=["medical-records"])

@router.post("", response_model=MedicalRecordResponse, status_code=201)
def create_medical_record(record: MedicalRecordCreate):
    """
    Create a new medical record for a patient
    """
    try:
        return MedicalRecordService.create_medical_record(record)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("", response_model=List[MedicalRecordResponse])
def get_medical_records(patient_id: Optional[UUID] = Query(None, description="Filter by patient ID")):
    """
    Get medical records. Optionally filter by patient_id.
    If patient_id is provided, returns records for that patient only.
    If not provided, returns all medical records.
    """
    try:
        return MedicalRecordService.get_medical_records(patient_id=patient_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{record_id}", response_model=MedicalRecordResponse)
def get_medical_record(record_id: UUID):
    """
    Get a specific medical record by ID
    """
    try:
        return MedicalRecordService.get_medical_record_by_id(record_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{record_id}", status_code=200)
def delete_medical_record(record_id: UUID):
    """
    Delete a medical record by ID
    """
    try:
        result = MedicalRecordService.delete_medical_record(record_id)
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


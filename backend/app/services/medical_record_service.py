from app.models.medical_record import MedicalRecord
from app.models.patient import Patient
from app.db.session import SessionLocal
from sqlalchemy.exc import IntegrityError
from uuid import UUID

class MedicalRecordService:
    @staticmethod
    def create_medical_record(data):
        """Create a new medical record"""
        db = SessionLocal()
        try:
            # Verify patient exists
            patient = db.query(Patient).filter(Patient.id == data.patient_id).first()
            if not patient:
                raise ValueError(f"Patient with id {data.patient_id} not found")
            
            # Create medical record
            medical_record = MedicalRecord(
                patient_id=data.patient_id,
                record_date=data.record_date,
                diagnosis=data.diagnosis,
                treatment=data.treatment,
                notes=data.notes,
                doctor_name=data.doctor_name
            )
            db.add(medical_record)
            db.commit()
            db.refresh(medical_record)
            return medical_record
        except IntegrityError as e:
            db.rollback()
            raise ValueError(f"Error creating medical record: {str(e)}")
        finally:
            db.close()
    
    @staticmethod
    def get_medical_records(patient_id: UUID = None):
        """Get medical records, optionally filtered by patient_id"""
        db = SessionLocal()
        try:
            query = db.query(MedicalRecord)
            
            if patient_id:
                # Verify patient exists
                patient = db.query(Patient).filter(Patient.id == patient_id).first()
                if not patient:
                    raise ValueError(f"Patient with id {patient_id} not found")
                query = query.filter(MedicalRecord.patient_id == patient_id)
            
            records = query.order_by(MedicalRecord.record_date.desc()).all()
            return records
        finally:
            db.close()
    
    @staticmethod
    def get_medical_record_by_id(record_id: UUID):
        """Get a specific medical record by ID"""
        db = SessionLocal()
        try:
            record = db.query(MedicalRecord).filter(MedicalRecord.id == record_id).first()
            if not record:
                raise ValueError(f"Medical record with id {record_id} not found")
            return record
        finally:
            db.close()
    
    @staticmethod
    def delete_medical_record(record_id: UUID):
        """Delete a medical record by ID"""
        db = SessionLocal()
        try:
            record = db.query(MedicalRecord).filter(MedicalRecord.id == record_id).first()
            if not record:
                raise ValueError(f"Medical record with id {record_id} not found")
            
            db.delete(record)
            db.commit()
            return {"message": f"Medical record {record_id} deleted successfully"}
        except IntegrityError as e:
            db.rollback()
            raise ValueError(f"Error deleting medical record: {str(e)}")
        finally:
            db.close()


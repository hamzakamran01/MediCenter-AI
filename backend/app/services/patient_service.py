from app.models.patient import Patient
from app.models.user import User
from app.db.session import SessionLocal
from sqlalchemy.exc import IntegrityError
import bcrypt

class PatientService:
    @staticmethod
    def create_patient(data):
        db = SessionLocal()
        try:
            # Check if user with this email already exists
            existing_user = db.query(User).filter(User.email == data.email).first()
            if existing_user:
                raise ValueError(f"User with email {data.email} already exists")
            
            # Hash password using bcrypt
            password_bytes = data.password.encode('utf-8')
            salt = bcrypt.gensalt()
            hashed_password = bcrypt.hashpw(password_bytes, salt).decode('utf-8')
            
            user = User(email=data.email, password_hash=hashed_password, role="patient")
            db.add(user)
            db.commit()
            db.refresh(user)
            patient = Patient(user_id=user.id, date_of_birth=data.date_of_birth, gender=data.gender)
            db.add(patient)
            db.commit()
            db.refresh(patient)
            return patient
        except IntegrityError as e:
            db.rollback()
            if "users_email_key" in str(e.orig):
                raise ValueError(f"User with email {data.email} already exists")
            raise
        finally:
            db.close()

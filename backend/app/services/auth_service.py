import bcrypt
# import jwt
from jose import jwt
from datetime import datetime, timedelta
from app.models.user import User
from app.models.patient import Patient
from app.db.session import SessionLocal

# Simple secret key - in production, use environment variable
SECRET_KEY = "123abc789"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

class AuthService:
    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """Verify a password against a hash"""
        return bcrypt.checkpw(
            plain_password.encode('utf-8'),
            hashed_password.encode('utf-8')
        )
    
    @staticmethod
    def create_access_token(data: dict):
        """Create JWT access token"""
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt
    
    @staticmethod
    def authenticate_patient(email: str, password: str):
        """Authenticate patient and return user and patient objects"""
        db = SessionLocal()
        try:
            # Find user by email
            user = db.query(User).filter(User.email == email).first()
            
            if not user:
                return None
            
            # Check if user is a patient
            if user.role != "patient":
                return None
            
            # Check if account is active
            if not user.is_active:
                return None
            
            # Verify password
            if not AuthService.verify_password(password, user.password_hash):
                return None
            
            # Get patient record
            patient = db.query(Patient).filter(Patient.user_id == user.id).first()
            
            if not patient:
                return None
            
            return {"user": user, "patient": patient}
        
        finally:
            db.close()
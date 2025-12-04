from fastapi import APIRouter, HTTPException
from app.schemas.patient import PatientCreate, PatientResponse
from app.schemas.auth import LoginRequest, LoginResponse, LogoutResponse
from app.services.patient_service import PatientService
from app.services.auth_service import AuthService

router = APIRouter(prefix="/patients", tags=["patients"])

@router.post("/register", response_model=PatientResponse)
def register_patient(patient: PatientCreate):
    try:
        print("Patient has been created successfully")
        return PatientService.create_patient(patient)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login", response_model=LoginResponse)
def login_patient(credentials: LoginRequest):
    """
    Login endpoint for patients
    Returns a JWT access token
    """
    # Authenticate the patient
    auth_result = AuthService.authenticate_patient(
        credentials.email, 
        credentials.password
    )

    if not auth_result:
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )
    
    user = auth_result["user"]
    patient = auth_result["patient"]
    
    # Create access token
    access_token = AuthService.create_access_token(
        data={
            "sub": str(user.id),
            "email": user.email,
            "role": user.role,
            "patient_id": str(patient.id)
        }
    )
    
    return LoginResponse(
        access_token=access_token,
        user_id=user.id,
        patient_id=patient.id,
        email=user.email
    )

@router.post("/logout", response_model=LogoutResponse)
def logout_patient():
    """
    Logout endpoint for patients
    Since we're using JWT tokens (stateless), logout is handled client-side
    by simply deleting the token
    """
    return LogoutResponse(
        message="Logout successful. Please delete the token on client side."
    )
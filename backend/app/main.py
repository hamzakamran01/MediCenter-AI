from fastapi import FastAPI
from app.routes import patients, medical_records, ai_assistant
from app.db.base import Base
from app.db.session import engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="MediCenter API")

# Include routers from routes/ directory
app.include_router(patients.router)
app.include_router(medical_records.router)
app.include_router(ai_assistant.router)

# Base URL
@app.get("/")
def root():
    return {"message": "MediCenter API is running"}

from fastapi import FastAPI
from app.routes import patients
from app.db.base import Base
from app.db.session import engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="MediCenter API")
app.include_router(patients.router)

@app.get("/")
def root():
    return {"message": "MediCenter API is running"}

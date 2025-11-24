from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "MediCenter API is running"}

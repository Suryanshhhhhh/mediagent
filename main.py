from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "MediAgent AI Running 🚀"}

@app.get("/triage")
def triage(symptom: str):
    if "chest pain" in symptom.lower():
        return {
            "severity": "critical",
            "doctor": "Cardiologist",
            "action": "Immediate attention required"
        }
    else:
        return {
            "severity": "moderate",
            "doctor": "General Physician",
            "action": "Book appointment"
        }
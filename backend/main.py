
from fastapi import FastAPI
from pydantic import BaseModel

from llm_service import generate_medical_report

app = FastAPI(
    title="Intelligent Medical Report Generator",
    description="AI-powered medical report generation using LLMs",
    version="1.0.0"
)


class MedicalReportRequest(BaseModel):
    patient_information: str


@app.get("/")
def home():
    return {
        "message": "Medical Report Generator API is running!"
    }


@app.post("/generate-report")
def generate_report(request: MedicalReportRequest):

    report = generate_medical_report(
        request.patient_information
    )

    return {
        "status": "success",
        "medical_report": report
    }

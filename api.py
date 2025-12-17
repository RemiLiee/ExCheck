from fastapi import FastAPI
from fastapi.responses import HTMLResponse, RedirectResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import os
import uuid
from engine.evaluate import evaluate_motor, find_rule_by_protection
from reports.pdf_generator import generate_motor_pdf

app = FastAPI(title="ExCheck MVP")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Get the base directory of this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.get("/")
def root(format: str = None):
    if format == "json":
        return {
            "message": "ExCheck MVP API",
            "endpoints": {
                "evaluate_motor": "/evaluate/motor (POST)",
                "docs": "/docs",
                "redoc": "/redoc"
            }
        }
    
    # Return index.html
    return FileResponse(os.path.join(BASE_DIR, "index.html"))

class MotorInput(BaseModel):
    zone: str
    protection: str
    temperature_class: str
    gas_group: str

@app.get("/index.html")
def get_index():
    return FileResponse(os.path.join(BASE_DIR, "index.html"))

@app.post("/evaluate/motor")
def evaluate(input: MotorInput):
    input_data = input.model_dump()
    rule = find_rule_by_protection(input_data['protection'])
    
    if not rule:
        return {
            "result": "NOT OK",
            "error": f"No rule found for protection type: {input_data['protection']}"
        }
    
    result = evaluate_motor(input_data, rule)

    return {
        "result": result,
        "rule_version": rule["rule_version"],
        "standard": rule["standards"]
    }

@app.post("/report/motor")
def generate_report(input: MotorInput):
    input_data = input.model_dump()
    rule = find_rule_by_protection(input_data['protection'])
    
    if not rule:
        return {
            "result": "NOT OK",
            "error": f"No rule found for protection type: {input_data['protection']}"
        }
    
    result = evaluate_motor(input_data, rule)
    rule_version = rule["rule_version"]

    filename = os.path.join(BASE_DIR, f"motor_report_{uuid.uuid4()}.pdf")

    generate_motor_pdf(
        data=input_data,
        result=result,
        rule_version=rule_version,
        filename=filename
    )

    return FileResponse(
        path=filename,
        filename="ExCheck_Motor_Assessment.pdf",
        media_type="application/pdf"
    )


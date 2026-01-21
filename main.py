from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pickle

app = FastAPI()

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load Model
print("⏳ Loading Model HR...")
try:
    with open('hr_model.pkl', 'rb') as f:
        model = pickle.load(f)
    print("✅ Model siap!")
except FileNotFoundError:
    print("❌ Model 'hr_model.pkl' gak ketemu! Jalanin train.py dulu.")

# Format Input Data
class EmployeeData(BaseModel):
    age: int
    daily_rate: int
    distance: int
    env_satisfaction: int
    job_satisfaction: int
    marital_status: int  
    income: float
    num_companies: int
    overtime: int        
    total_years: int

@app.get("/")
def home():
    return {"message": "HR Analytics System Ready"}

@app.post("/predict")
def predict_attrition(data: EmployeeData):
    # Susun data jadi array
    features = [[
        data.age,
        data.daily_rate,
        data.distance,
        data.env_satisfaction,
        data.job_satisfaction,
        data.marital_status,
        data.income,
        data.num_companies,
        data.overtime,
        data.total_years
    ]]
    
    
    prediction = model.predict(features)[0]
    probabilitas = model.predict_proba(features).max() * 100
    
    if prediction == 1:
        status = "BERPOTENSI RESIGN ⚠️"
        message = "Karyawan ini memiliki risiko tinggi untuk keluar."
    else:
        status = "LOYAL / AMAN ✅"
        message = "Karyawan diprediksi akan tetap bertahan."
    
    return {
        "status": status,
        "message": message,
        "confidence": f"{probabilitas:.1f}%"
    }
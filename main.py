from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import models
import schemas
import os
from pydantic import BaseModel

# डेटाबेस टेबल्स क्रिएट करें
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Veerangana Balidan Mela API",
    description="Backend API for VBM 2026 Scholarship and Donation Portal",
    version="1.0.0"
)

# CORS (ताकि Next.js से डेटा आ सके)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Veerangana Balidan Mela API", "status": "Active"}


# --- वीरांगना स्कॉलरशिप API Endpoints ---

@app.post("/scholarships/", response_model=schemas.ScholarshipResponse)
def apply_for_scholarship(application: schemas.ScholarshipCreate, db: Session = Depends(get_db)):
    # 1. चेक करें कि इस ईमेल से पहले तो अप्लाई नहीं किया गया है
    existing_user = db.query(models.ScholarshipApplicant).filter(models.ScholarshipApplicant.email == application.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="इस ईमेल आईडी से पहले ही आवेदन किया जा चुका है।")
    
    # 2. डेटाबेस में नया रिकॉर्ड बनाएं
    new_application = models.ScholarshipApplicant(**application.model_dump())
    db.add(new_application)
    db.commit()
    db.refresh(new_application) # सेव होने के बाद जेनरेट हुई ID प्राप्त करने के लिए
    return new_application

@app.get("/scholarships/", response_model=list[schemas.ScholarshipResponse])
def get_all_applications(db: Session = Depends(get_db)):
    # एडमिन डैशबोर्ड के लिए सभी एप्लिकेशन्स देखने का रूट
    applications = db.query(models.ScholarshipApplicant).all()
    return applications


# --- कृतज्ञ राष्ट्र (Donation) API Endpoints ---

@app.post("/donations/", response_model=schemas.DonationResponse)
def create_donation(donation: schemas.DonationCreate, db: Session = Depends(get_db)):
    # डेटाबेस में नया डोनेशन रिकॉर्ड बनाएं
    new_donation = models.DonationRecord(**donation.model_dump())
    db.add(new_donation)
    db.commit()
    db.refresh(new_donation)
    
    # भविष्य में हम यहाँ Razorpay/Cashfree का पेमेंट लिंक जेनरेट करने का लॉजिक भी जोड़ सकते हैं
    return new_donation

@app.get("/donations/", response_model=list[schemas.DonationResponse])
def get_all_donations(db: Session = Depends(get_db)):
    # एडमिन डैशबोर्ड के लिए: यह देखने के लिए कि कुल कितना डोनेशन आया है
    donations = db.query(models.DonationRecord).all()
    return donations


# --- एडमिन लॉगिन (Admin Authentication) API ---

# एडमिन लॉगिन के लिए Pydantic Schema
class LoginRequest(BaseModel):
    username: str
    password: str

@app.post("/admin/login")
def admin_login(creds: LoginRequest):
    # .env फाइल से सही आईडी-पासवर्ड लाएं (अगर न मिले तो डिफॉल्ट 'admin' मानेगा)
    correct_user = os.getenv("ADMIN_USERNAME", "admin")
    correct_pass = os.getenv("ADMIN_PASSWORD", "balidan@2026")

    if creds.username == correct_user and creds.password == correct_pass:
        return {"access_token": "vbm-secret-admin-token", "message": "Login Successful"}
    else:
        raise HTTPException(status_code=401, detail="गलत यूज़रनेम या पासवर्ड!")
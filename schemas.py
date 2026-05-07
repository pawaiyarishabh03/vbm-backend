from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

# यहाँ हमने PaymentStatus को भी इम्पोर्ट कर लिया है
from models import ApplicationStatus, PaymentStatus 

# --- 1. वीरांगना स्कॉलरशिप (Scholarship) Schemas ---

class ScholarshipCreate(BaseModel):
    full_name: str
    email: EmailStr
    phone_number: str
    city: Optional[str] = "Gwalior"
    education_level: str
    defense_branch: str
    family_income: Optional[str] = None
    statement_of_purpose: Optional[str] = None

class ScholarshipResponse(ScholarshipCreate):
    id: int
    status: ApplicationStatus
    applied_at: datetime

    class Config:
        from_attributes = True


# --- 2. कृतज्ञ राष्ट्र (Donation) Schemas ---

class DonationCreate(BaseModel):
    donor_name: str
    email: EmailStr
    phone_number: str
    amount: int
    message: Optional[str] = None

class DonationResponse(DonationCreate):
    id: int
    payment_status: PaymentStatus
    donated_at: datetime

    class Config:
        from_attributes = True
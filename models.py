from sqlalchemy import Column, Integer, String, Text, DateTime, Enum
from database import Base
from datetime import datetime
import enum

# एप्लिकेशन के स्टेटस को ट्रैक करने के लिए Enum
class ApplicationStatus(str, enum.Enum):
    PENDING = "PENDING"
    REVIEWED = "REVIEWED"
    SELECTED = "SELECTED"
    REJECTED = "REJECTED"

# स्कॉलरशिप एप्लिकेंट्स का टेबल
class ScholarshipApplicant(Base):
    __tablename__ = "scholarship_applicants"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    phone_number = Column(String, nullable=False)
    city = Column(String, default="Gwalior")
    education_level = Column(String, nullable=False) # e.g., 12th Pass, Pursuing Graduation
    defense_branch = Column(String, nullable=False) # NDA, CDS, AFCAT
    family_income = Column(String) 
    statement_of_purpose = Column(Text) # छात्रा सेना में क्यों जाना चाहती है?
    status = Column(Enum(ApplicationStatus), default=ApplicationStatus.PENDING)
    applied_at = Column(DateTime, default=datetime.utcnow)

# --- कृतज्ञ राष्ट्र (Donation) Models ---

class PaymentStatus(str, enum.Enum):
    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

class DonationRecord(Base):
    __tablename__ = "donation_records"

    id = Column(Integer, primary_key=True, index=True)
    donor_name = Column(String, nullable=False)
    email = Column(String, index=True, nullable=False)
    phone_number = Column(String, nullable=False)
    amount = Column(Integer, nullable=False) # डोनेशन की राशि
    message = Column(Text, nullable=True) # शहीद परिवारों या सेना के लिए डोनर का संदेश
    payment_status = Column(Enum(PaymentStatus), default=PaymentStatus.PENDING)
    donated_at = Column(DateTime, default=datetime.utcnow)
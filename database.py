import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

# .env फाइल से एनवायरनमेंट वेरिएबल्स लोड करें
load_dotenv()

SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")

# डेटाबेस इंजन बनाएं
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# सेशन मेकर बनाएं (हर API रिक्वेस्ट के लिए डेटाबेस सेशन)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# सभी मॉडल्स के लिए बेस क्लास
Base = declarative_base()

# Dependency फंक्शन (ताकि API कॉल के बाद कनेक्शन अपने आप बंद हो जाए)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
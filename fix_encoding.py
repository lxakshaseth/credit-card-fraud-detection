

files = {
    "backend/main.py": """
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
from backend.db import SessionLocal, TransactionLog

app = FastAPI(title="Fraud Detection API")

model = joblib.load("backend/model/fraud_model.pkl")
scaler = joblib.load("backend/model/scaler.pkl")

class Transaction(BaseModel):
    amount: float
    features: list

@app.post("/predict")
def predict(txn: Transaction):
    data = [txn.amount] + txn.features
    data[0] = scaler.transform([[data[0]]])[0][0]

    prob = model.predict_proba([data])[0][1]
    fraud = int(prob > 0.25)

    db = SessionLocal()
    db.add(TransactionLog(
        amount=txn.amount,
        fraud_probability=prob,
        result="Fraud" if fraud else "Normal"
    ))
    db.commit()
    db.close()

    return {
        "fraud_probability": round(prob, 4),
        "fraud_detected": fraud
    }
""",

    "backend/db.py": """
from sqlalchemy import create_engine, Column, Integer, Float, String
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/frauddb"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class TransactionLog(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True)
    amount = Column(Float)
    fraud_probability = Column(Float)
    result = Column(String)

Base.metadata.create_all(bind=engine)
"""
}

for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

print("✅ Files rewritten in pure UTF-8 successfully")

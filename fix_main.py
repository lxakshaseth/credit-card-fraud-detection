code = """from fastapi import FastAPI
from pydantic import BaseModel
import joblib
from backend.db import SessionLocal, TransactionLog

app = FastAPI(title="Fraud Detection API")

model = joblib.load("backend/model/fraud_model.pkl")

class Transaction(BaseModel):
    amount: float
    features: list

@app.post("/predict")
def predict(txn: Transaction):
    if len(txn.features) != 28:
        return {"error": "features must contain 28 values"}

    data = [txn.amount] + txn.features

    prob = model.predict_proba([data])[0][1]
    fraud = int(prob > 0.5)

    db = SessionLocal()
    db.add(TransactionLog(
        amount=txn.amount,
        fraud_probability=float(prob),
        result="Fraud" if fraud else "Normal"
    ))
    db.commit()
    db.close()

    return {
        "fraud_probability": round(float(prob), 4),
        "fraud_detected": fraud
    }
"""

with open("backend/main.py", "w", encoding="utf-8") as f:
    f.write(code)

print("✅ backend/main.py rewritten cleanly (UTF-8, no null bytes)")

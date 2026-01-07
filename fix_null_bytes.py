import pathlib

code = (
    "from fastapi import FastAPI\n"
    "from pydantic import BaseModel\n"
    "import joblib\n"
    "from backend.db import SessionLocal, TransactionLog\n\n"
    "app = FastAPI(title='Fraud Detection API')\n\n"
    "model = joblib.load('backend/model/fraud_model.pkl')\n\n"
    "class Transaction(BaseModel):\n"
    "    amount: float\n"
    "    features: list\n\n"
    "@app.get('/')\n"
    "def home():\n"
    "    return {'message': 'Fraud Detection API is running', 'docs': '/docs'}\n\n"
    "@app.post('/predict')\n"
    "def predict(txn: Transaction):\n"
    "    if len(txn.features) != 28:\n"
    "        return {'error': 'features must contain 28 values'}\n\n"
    "    data = [txn.amount] + txn.features\n"
    "    prob = model.predict_proba([data])[0][1]\n"
    "    fraud = int(prob > 0.5)\n\n"
    "    db = SessionLocal()\n"
    "    db.add(TransactionLog(amount=txn.amount, fraud_probability=float(prob), result='Fraud' if fraud else 'Normal'))\n"
    "    db.commit()\n"
    "    db.close()\n\n"
    "    return {'fraud_probability': round(float(prob), 4), 'fraud_detected': fraud}\n"
)

path = pathlib.Path("backend/main.py")
path.write_bytes(code.encode("utf-8"))

print("✅ backend/main.py rewritten in PURE UTF-8 (null bytes removed forever)")

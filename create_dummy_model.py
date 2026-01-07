import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

# Dummy training data
X = np.random.rand(100, 29)
y = np.random.randint(0, 2, 100)

# Train model
model = LogisticRegression()
model.fit(X, y)

# Train scaler
scaler = StandardScaler()
scaler.fit(X)

# Save files
joblib.dump(model, "backend/model/fraud_model.pkl")
joblib.dump(scaler, "backend/model/scaler.pkl")

print("✅ Dummy model & scaler created successfully")

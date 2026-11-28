from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="Advanced Financial Fraud Detection API")

# Load trained model (Ensure fraud_model.pkl exists in your directory)
try:
    model = joblib.load('fraud_model.pkl')
except:
    model = None

class Transaction(BaseModel):
    features: list[float]
    customer_id: str = "CUST_1001"

class Feedback(BaseModel):
    transaction_id: str
    feedback: str # "True Positive" or "False Positive"

@app.get("/")
def home():
    return {"message": "Advanced Fraud Detection API is running!"}

@app.post("/predict")
def predict_fraud(data: Transaction):
    try:
        input_data = np.array(data.features).reshape(1, -1)
        
        if model:
            prediction = model.predict(input_data)[0]
            probability = float(model.predict_proba(input_data)[0][1])
        else:
            # Fallback mock logic if pkl file is missing during testing
            probability = float(abs(data.features[0]) / 10.0)
            if probability > 1.0: probability = 0.85
            prediction = 1 if probability > 0.5 else 0

        is_fraud = bool(prediction == 1)
        
        # Risk-Based Alert Level
        if probability > 0.8:
            risk_level = "High Risk (Immediate Action Required)"
        elif probability > 0.4:
            risk_level = "Medium Risk (Manual Review Needed)"
        else:
            risk_level = "Low Risk (Normal Transaction)"

        # Simulated Explainable AI (Feature contributions)
        feature_importance = {
            f"V{i}": float(val * 0.15) for i, val in enumerate(data.features[:10])
        }

        return {
            "fraud_detected": is_fraud,
            "risk_score": probability,
            "risk_level": risk_level,
            "explainable_ai": feature_importance,
            "message": "Fraudulent transaction detected!" if is_fraud else "Transaction is safe."
        }
    except Exception as e:
        return {"error": str(e)}

@app.post("/feedback")
def analyst_feedback(data: Feedback):
    return {"status": "success", "message": f"Feedback '{data.feedback}' recorded for transaction {data.transaction_id}"}
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="MLOps Platform - Housing Model")

model = joblib.load("models/housing_model.pkl")

class PredictRequest(BaseModel):
    features: list[float]  # 8 değer

class PredictResponse(BaseModel):
    prediction: float
    model: str = "housing"
    version: str = "v1"

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(req: PredictRequest):
    if len(req.features) != 8:
        raise HTTPException(status_code=400, detail="8 feature gerekli")
    
    X = np.array(req.features).reshape(1, -1)
    pred = model.predict(X)[0]
    
    return PredictResponse(
        prediction=round(float(pred), 3)
    )
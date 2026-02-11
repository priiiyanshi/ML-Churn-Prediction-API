from fastapi import FastAPI
import joblib
import numpy as np

app = FastAPI()

model = joblib.load("churn_model.pkl")

@app.get("/")
def home():
    return {"message": "Churn Prediction API Running"}

@app.post("/predict")
def predict(tenure: int, monthly_charges: float):
    data = np.array([[tenure, monthly_charges]])
    prediction = model.predict(data)[0]
    return {"churn_prediction": int(prediction)}

# Churn Prediction API

## Overview
This project:
- Trains a RandomForest churn prediction model
- Deploys model using FastAPI
- Provides real-time prediction endpoint

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Train model:
   python model/train.py

3. Start API:
   uvicorn app.main:app --reload

4. Open browser:
   http://127.0.0.1:8000/docs

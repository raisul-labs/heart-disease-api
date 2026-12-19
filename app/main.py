
import joblib
import pandas as pd

from pathlib import Path
from fastapi import FastAPI, HTTPException

from app.schemas import HeartDiseaseInput


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "heart_model.joblib"


# Initialize FastAPI
app = FastAPI(
    title="Heart Disease Prediction API",
    description=(
        "A Machine Learning API for predicting "
        "the presence or absence of heart disease."
    ),
    version="1.0.0"
)


# Load trained model
if not MODEL_PATH.exists():
    raise RuntimeError("Trained model file not found!")

artifact = joblib.load(MODEL_PATH)

model = artifact["model"]
features = artifact["features"]
model_type = artifact["model_type"]


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Heart Disease Prediction API",
        "status": "running",
        "documentation": "/docs"
    }


# Health endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy",
        "message": "API is running successfully"
    }


# Model information endpoint
@app.get("/info")
def info():
    return {
        "project": "Heart Disease Prediction API",
        "model_type": model_type,
        "total_features": len(features),
        "features": features
    }


# Prediction endpoint
@app.post("/predict")
def predict(data: HeartDiseaseInput):

    try:
        # Convert input into dictionary
        input_data = data.model_dump()

        # Create DataFrame
        input_df = pd.DataFrame(
            [input_data],
            columns=features
        )

        # Generate prediction
        prediction = model.predict(input_df)[0]

        # Convert prediction to integer
        prediction = int(prediction)

        # Prepare response
        return {
            "heart_disease": bool(prediction),
            "prediction": prediction,
            "result": (
                "Presence of heart disease"
                if prediction == 1
                else "Absence of heart disease"
            )
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction error: {str(error)}"
        )
       #
# Heart Disease Prediction API

A Machine Learning REST API built with **Python, FastAPI, Scikit-learn, and Docker** to predict the presence or absence of heart disease.

The API is deployed on Render and provides endpoints for health checks, model information, and predictions.

## Live Deployment

- **API URL:** https://heart-disease-api-k1us.onrender.com
- **API Documentation:** https://heart-disease-api-k1us.onrender.com/docs
- **Health Check:** https://heart-disease-api-k1us.onrender.com/health

## Features

- Machine Learning classification using Random Forest.
- Model saved and loaded using Joblib.
- FastAPI REST API.
- Pydantic input validation.
- Docker containerization.
- Docker Compose support.
- Cloud deployment using Render.

## Project Structure

```text
heart-disease-api/
│
├── app/
│   ├── main.py
│   └── schemas.py
│
├── data/
├── model/
│   └── heart_model.joblib
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── train_model.ipynb
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| GET | `/info` | Model information |
| POST | `/predict` | Predict heart disease |

## Prediction Example

**Request:**

```json
{
  "age": 52,
  "sex": 1,
  "cp": 0,
  "trestbps": 125,
  "chol": 212,
  "fbs": 0,
  "restecg": 1,
  "thalach": 168,
  "exang": 0,
  "oldpeak": 1.0,
  "slope": 2,
  "ca": 0,
  "thal": 2
}
```

**Example Response:**

```json
{
  "heart_disease": true,
  "prediction": 1,
  "result": "Presence of heart disease"
}
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/raisul-labs/heart-disease-api.git
cd heart-disease-api
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the API:

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8000/docs
```

## Run with Docker

Build the Docker image:

```bash
docker compose build
```

Start the container:

```bash
docker compose up
```

Open the API documentation:

```text
http://localhost:8000/docs
```

Stop the container:

```bash
docker compose down
```

## Technologies Used

- Python
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Pydantic
- Docker
- Docker Compose
- Render

## Dataset

Heart Disease Dataset from Kaggle:

https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset

## Disclaimer

This project is developed for educational and machine learning deployment purposes only. Predictions are not medical diagnoses and should not be used as a substitute for professional medical advice.

## Author

**MD Raisul Islam**

GitHub: https://github.com/raisul-labs
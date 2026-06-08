from fastapi import FastAPI

from app.model import predict_churn

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "Bank Churn API Running"
    }


@app.post("/predict")
def predict(data: dict):

    prediction = predict_churn(data)

    return {
        "prediction": prediction
    }
import os
import pickle
import pandas as pd

current_dir = os.path.dirname(__file__)

model_path = os.path.join(
    current_dir,
    "..",
    "model.pkl"
)

with open(model_path, "rb") as f:
    model = pickle.load(f)


def predict_churn(data):
    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]

    return int(prediction)
# 🏦 Bank Churn Prediction App

An end-to-end Machine Learning project that predicts whether a bank customer will churn using a trained classification model, served via a FastAPI backend and accessed through a Streamlit frontend.

---

## 🚀 Project Overview

This project demonstrates a complete ML deployment pipeline:

* Data preprocessing & model training (Scikit-learn)
* Model serialization using Pickle
* REST API development using FastAPI
* Interactive UI using Streamlit
* End-to-end communication between frontend and backend

---

## 📊 Problem Statement

Predict whether a bank customer will **leave (churn)** or **stay** based on features such as:

* Credit Score
* Geography
* Gender
* Age
* Balance
* Number of Products
* Active Membership status
* Estimated Salary

Target:

* `0 → Customer stays`
* `1 → Customer churns`

---

## 🧠 Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn
* FastAPI
* Uvicorn
* Streamlit
* Requests

---

## 📁 Project Structure

```
Bank-churn-app/
│
├── data/
│   └── bank_churn.csv
│
├── model_training/
│   └── train.py
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   └── model.py
│   ├── model.pkl
│   └── requirements.txt
│
├── frontend/
│   ├── app.py
│   └── requirements.txt
│
└── README.md
```

---

## ⚙️ How It Works

1. Dataset is loaded and preprocessed
2. A Random Forest model is trained
3. Model is saved as `model.pkl`
4. FastAPI loads the model and exposes `/predict`
5. Streamlit frontend sends user input to API
6. API returns prediction (0 or 1)
7. UI displays result (Stay or Churn)

---

## 🏋️ Model Training

Run training script:

```bash
python model_training/train.py
```

This will:

* Train a RandomForestClassifier
* Evaluate accuracy
* Save model to `backend/model.pkl`

---

## ⚡ Run FastAPI Backend

```bash
cd backend
uvicorn app.main:app --reload
```

API will be available at:

* Home: http://127.0.0.1:8000
* Docs: http://127.0.0.1:8000/docs
* Predict: `/predict`

---

## 🧪 API Example

### Request

```json
{
  "CreditScore": 650,
  "Geography": "France",
  "Gender": "Male",
  "Age": 40,
  "Tenure": 5,
  "Balance": 50000,
  "Num Of Products": 2,
  "Has Credit Card": 1,
  "Is Active Member": 0,
  "Estimated Salary": 70000
}
```

### Response

```json
{
  "prediction": 1
}
```

---

## 🎨 Run Streamlit Frontend

```bash
cd frontend
streamlit run app.py
```

Frontend will open at:

```
http://localhost:8501
```

---

## 🔗 End-to-End Flow

Streamlit UI → FastAPI `/predict` → ML Model → Response → UI Display

---

## 📈 Future Improvements

* Add Docker support
* Deploy on AWS / Render / HuggingFace Spaces
* Add model explainability (SHAP)
* Add database logging for predictions
* Improve UI design

---

## 🎥 Demo

A screen recording demonstrates:

* Backend running (FastAPI)
* API testing via Swagger
* Streamlit UI interaction
* Prediction output

---

## 👩‍💻 Author

Built as a learning project for ML deployment practice.

---

## ⭐ Key Learning Outcomes

* End-to-end ML pipeline development
* API design with FastAPI
* Frontend integration using Streamlit
* Real-world deployment structure

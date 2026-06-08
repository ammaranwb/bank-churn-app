import streamlit as st
import requests

st.title("Bank Churn Prediction")

credit_score = st.number_input(
    "Credit Score",
    value=600
)

geography = st.selectbox(
    "Geography",
    ["France", "Germany", "Spain"]
)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

age = st.number_input(
    "Age",
    value=35
)

tenure = st.number_input(
    "Tenure",
    value=5
)

balance = st.number_input(
    "Balance",
    value=50000.0
)

products = st.number_input(
    "Num Of Products",
    value=2
)

credit_card = st.selectbox(
    "Has Credit Card",
    [0, 1]
)

active_member = st.selectbox(
    "Is Active Member",
    [0, 1]
)

salary = st.number_input(
    "Estimated Salary",
    value=60000.0
)

if st.button("Predict"):

    payload = {
        "CreditScore": credit_score,
        "Geography": geography,
        "Gender": gender,
        "Age": age,
        "Tenure": tenure,
        "Balance": balance,
        "Num Of Products": products,
        "Has Credit Card": credit_card,
        "Is Active Member": active_member,
        "Estimated Salary": salary
    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=payload
    )

    prediction = response.json()["prediction"]

    if prediction == 1:
        st.error("Customer Likely To Churn")
    else:
        st.success("Customer Likely To Stay")

import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ======================
# Load Dataset
# ======================

df = pd.read_csv("../data/bank_churn_modelling.csv")

print(df.head())

# ======================
# Remove Unnecessary Columns
# ======================

df = df.drop(
    columns=[
        "CustomerId",
        "Surname"
    ]
)

# ======================
# Features and Target
# ======================

X = df.drop("Churn", axis=1)

y = df["Churn"]

# ======================
# Identify Categorical Columns
# ======================

categorical_features = [
    "Geography",
    "Gender"
]

# All remaining columns are numeric

numeric_features = [
    col for col in X.columns
    if col not in categorical_features
]

# ======================
# Preprocessing
# ======================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)

# ======================
# Model Pipeline
# ======================

model = Pipeline([
    ("preprocessor", preprocessor),
    (
        "classifier",
        RandomForestClassifier(
            n_estimators=100,
            random_state=42
        )
    )
])

# ======================
# Train/Test Split
# ======================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ======================
# Train
# ======================

model.fit(X_train, y_train)

# ======================
# Evaluate
# ======================

predictions = model.predict(X_test)

print("\nAccuracy:")
print(accuracy_score(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions))

# ======================
# Save Model
# ======================

with open("../backend/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("\nModel saved successfully as model.pkl")
# ============================================
# Diabetes Prediction System - LightGBM Model
# Final Year Engineering Project
# ============================================

import pandas as pd
import numpy as np
import lightgbm as lgb
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# -----------------------------
# 1. Load Dataset
# -----------------------------

data = pd.read_csv("dataset/diabetes.csv")

print("Dataset Loaded Successfully")
print(data.head())

# -----------------------------
# 2. Data Preprocessing
# -----------------------------

# Replace zero values (invalid medical values) with NaN
columns_to_replace = ["Glucose", "BloodPressure", "BMI", "Insulin"]

for column in columns_to_replace:
    data[column] = data[column].replace(0, np.nan)
    data[column].fillna(data[column].median(), inplace=True)

# Features and Target
X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# -----------------------------
# 3. Feature Scaling
# -----------------------------

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Save scaler
joblib.dump(scaler, "scaler.pkl")

# -----------------------------
# 4. Train-Test Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# -----------------------------
# 5. LightGBM Model
# -----------------------------

model = lgb.LGBMClassifier(
    n_estimators=200,
    learning_rate=0.05,
    max_depth=5,
    random_state=42
)

model.fit(X_train, y_train)

# -----------------------------
# 6. Model Evaluation
# -----------------------------

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print(f"\nModel Accuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# -----------------------------
# 7. Save Model
# -----------------------------

joblib.dump(model, "model.pkl")

print("\nModel Saved Successfully as model.pkl")

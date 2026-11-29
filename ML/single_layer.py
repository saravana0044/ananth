import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import SGDRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("Data sets\\SuperMarket Analysis.csv")

# Handle missing values
df = df.replace(" ?", pd.NA)
df = df.dropna()

# Encode categorical columns
for col in df.select_dtypes(include=["object", "str"]).columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col].astype(str))

# Display dataset
print("Dataset columns:")
print(df.columns)

print("\nDataset preview:")
print(df.head())

# Split input and output
X = df.drop("Rating", axis=1)
y = df["Rating"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Feature scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Single-layer neural network model
model = SGDRegressor(
    max_iter=1000,
    tol=1e-3,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Evaluation
y_test_array = np.array(y_test)
y_pred_array = np.array(y_pred)

accuracy = np.mean(
    np.abs(y_test_array - y_pred_array) <= 0.5
) * 100

print("\nSingle-Layer Model Accuracy:",
      round(accuracy, 2), "%")

print("Mean Absolute Error:",
      mean_absolute_error(y_test, y_pred))

print("Mean Squared Error:",
      mean_squared_error(y_test, y_pred))

print("R2 Score:",
      r2_score(y_test, y_pred))
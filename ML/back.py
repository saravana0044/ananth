import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import accuracy_score, classification_report

df = pd.read_csv("Data sets\\SuperMarket Analysis.csv")

df = df.replace("?", pd.NA).dropna()

print("Dataset columns:")
print(df.columns)

print("\nDataset preview:")
print(df.head())

X = df.drop("Rating", axis=1)
y = df["Rating"]

X = pd.get_dummies(X)

le = LabelEncoder()
y = le.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train) 
X_test = scaler.transform(X_test)

model = MLPRegressor(
    hidden_layer_sizes=(100, 50),
    activation="relu",
    solver="adam",
    learning_rate_init=0.01,
    max_iter=1000,
    random_state=42
)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)
                                                               
accuracy = np.mean( np.abs(np.array(y_test) - np.array(y_pred)) <= 0.5) * 100

print("Accuracy:", round(accuracy, 2), "%")


'''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler


df = pd.read_csv("Data sets\\SuperMarket Analysis.csv")


df = df.replace(' ?', pd.NA)
df = df.dropna()


le = LabelEncoder()

for col in df.columns:
    if df[col].dtype == 'str':
        df[col] = le.fit_transform(df[col])


X = df.drop('Rating', axis=1) 
y = df['Rating']

scaler = StandardScaler()
X = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report   

mlp = MLPClassifier(
    hidden_layer_sizes=(64,32),
    activation='relu',
    solver='adam',
    max_iter=500,
    random_state=42
)

mlp.fit(X_train, y_train)

y_pred = mlp.predict(X_test)

print("MLP Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))
'''

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import accuracy_score, classification_report

df = pd.read_csv("Data sets\\SuperMarket Analysis.csv")

df = df.replace(" ?", pd.NA)
df = df.dropna()

for col in df.select_dtypes(include=["object", "str"]).columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col].astype(str))

print("Dataset columns:")
print(df.columns)

print("\nDataset preview:")
print(df.head())

X = df.drop("Rating", axis=1)
y = df["Rating"]

X_train, X_test, y_train, y_test = train_test_split( X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

mlp = MLPRegressor(
    hidden_layer_sizes=(100, 50),
    activation='relu',
    solver='adam',
    max_iter=1000,
    random_state=42
)

mlp.fit(X_train, y_train)

y_pred = mlp.predict(X_test)

y_test_array = np.array(y_test)
y_pred_array = np.array(y_pred)

accuracy = np.mean(np.abs(y_test_array - y_pred_array) <= 0.5) * 100

print("MLP Accuracy:", round(accuracy, 2), "%")

y_pred = mlp.predict(X_test)
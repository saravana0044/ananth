import pandas as pd
import numpy as np
from tensorflow import keras
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler

# -----------------------------------
# Load Dataset
# -----------------------------------
data = pd.read_csv("Data sets\\adult.csv")

print("Original Dataset Shape:", data.shape)

# Remove spaces from column names
data.columns = data.columns.str.strip()

# -----------------------------------
# Replace ? with NaN
# -----------------------------------
data.replace("?", np.nan, inplace=True)

# Remove missing values
data.dropna(inplace=True)

# -----------------------------------
# Remove spaces from categorical values
# -----------------------------------
for col in data.select_dtypes(include="object").columns:
    data[col] = data[col].astype(str).str.strip()

print("After Cleaning:", data.shape)

# -----------------------------------
# Find Target Column
# -----------------------------------
target = "income"

if target not in data.columns:
    print("Target column not found!")
    print("Available columns:", data.columns.tolist())
    exit()

# -----------------------------------
# Encode Categorical Columns
# -----------------------------------
for col in data.select_dtypes(include="object").columns:
    encoder = LabelEncoder()
    data[col] = encoder.fit_transform(data[col])

# -----------------------------------
# Features and Target
# -----------------------------------
X = data.drop(target, axis=1)
y = data[target]

# -----------------------------------
# Train Test Split
# -----------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# -----------------------------------
# Feature Scaling
# -----------------------------------
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# -----------------------------------
# Reshape Data for RNN
# -----------------------------------
# RNN input format:
# samples, timesteps, features

X_train = X_train.reshape(
    X_train.shape[0],
    1,
    X_train.shape[1]
)

X_test = X_test.reshape(
    X_test.shape[0],
    1,
    X_test.shape[1]
)

print("RNN Input Shape:", X_train.shape)

# -----------------------------------
# Create RNN Model
# -----------------------------------
model = keras.Sequential([
    keras.layers.Input(shape=(1, X_train.shape[2])),

    keras.layers.SimpleRNN(
        32,
        activation="relu"
    ),

    keras.layers.Dense(
        1,
        activation="sigmoid"
    )
])

# -----------------------------------
# Compile Model
# -----------------------------------
model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"]
)

# -----------------------------------
# Display Model
# -----------------------------------
model.summary()

# -----------------------------------
# Training
# -----------------------------------
history = model.fit(
    X_train,
    y_train,
    epochs=10,
    batch_size=32,
    validation_split=0.2
)

# -----------------------------------
# Testing
# -----------------------------------
loss, accuracy = model.evaluate(
    X_test,
    y_test,
    verbose=0
)

print("\nTest Accuracy:",
      round(accuracy * 100, 2), "%")

# -----------------------------------
# Prediction
# -----------------------------------
prediction = model.predict(
    X_test[:5],
    verbose=0
)

print("\nPredictions:")

for i, p in enumerate(prediction):

    if p[0] >= 0.5:
        print(
            "Person", i + 1,
            ": Income >50K"
        )

    else:
        print(
            "Person", i + 1,
            ": Income <=50K"
        )
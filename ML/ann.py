import pandas as pd 
import numpy as np 
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler,LabelEncoder
from sklearn.impute import SimpleImputer
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

data=pd.read_csv("Data sets\\tnea_students_10000_synthetic.csv")
data.columns=data.columns.str.strip()

data=data.replace(r'^\s*\?\s*$',np.nan,regex=True)
data=data.dropna()

for col in  data.select_dtypes(include="object").columns:
    data[col]=data[col].str.strip

x=data.drop("allotted_department",axis=1)
y=data["allotted_department"]

x=pd.get_dummies(x,drop_first=True)
y=LabelEncoder().fit_transform(y)

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42) 

scaler=StandardScaler()
X_train=scaler.fit_transform(x_train)
X_test=scaler.transform(x_test)


model = Sequential([
    Dense(16, activation='relu', input_shape=(X_train.shape[1],)),
    Dense(8, activation='relu'),
    Dense(4, activation='relu'),      
    Dense(1, activation='sigmoid')
])

model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

model.fit(
    X_train,
    y_train,
    epochs=10,
    batch_size=32,
    validation_split=0.2
)

loss, accuracy = model.evaluate(X_test, y_test)
print("Test Accuracy:", accuracy)

y_pred = (model.predict(X_test) > 0.5).astype(int)
print("First 10 predictions:", y_pred[:10].flatten())
import pandas as pd 
import joblib

gk=joblib.load("mod.plk")
ag=joblib.load("gender.plk")
tk=joblib.load("smoking.plk")

data3=pd.DataFrame({
    'gender':ag.fit_transform(['Male']),
    'age':35,
    'hypertension':0,
    'heart_disease':1,
    'smoking_history':tk.fit_transform(['never']),
    'bmi':27.32,
    'HbA1c_level':4.8,
    'blood_glucose_level':140
})

at=gk.predict(data3)

print("Prediction:",at)
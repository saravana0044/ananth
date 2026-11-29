import pandas as pd 
import joblib

ak=joblib.load("extra.plk")



data2=pd.DataFrame({
    'Hours Studied':7,
    'Previous Scores':78,
    'Extracurricular Activities':ak.fit_transform(['yes']),
    'Sleep Hours':7,
    'Sample Question Papers Practiced':12
}
)

at = ak.predict(data2)

print("Prediction:", at)
import pandas as pd 
import joblib

uk=joblib.load("model.plk")
us=joblib.load("location.plk")
gh=joblib.load("condition.plk")
jk=joblib.load("garage.plk")


data2=pd.DataFrame({
    'Area':3590,
    'Bedrooms':2,
    'Bathrooms':2,
    'Floors':1,
    'YearBuilt':2000,
    'Location':us.fit_transform(['Urban']),
    'Condition':gh.fit_transform(['good']),
    'Garage':jk.fit_transform(['yes'])

}
)

at=uk.predict(data2)

print("Prediction:",at)
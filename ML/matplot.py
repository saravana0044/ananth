'''import pandas as pd

data= pd.read_csv('vscode\\air_space.csv')
print(data)

data1=data.drop('Gender',axis=1)
print(data1)

x = data1.drop('satisfaction',axis=1)
y = data1['satisfaction']

x = pd.get_dummies(x)

from sklearn.model_selection import train_test_split

xtrain, xtest, ytrain, ytest = train_test_split(x,y,test_size=0.20)

from sklearn.ensemble import RandomForestClassifier
import joblib
rf = RandomForestClassifier()
rf.fit(xtrain,ytrain)
prd=rf.predict(xtest)
print(prd)

from sklearn.metrics import accuracy_score
print(accuracy_score(prd,ytest))'''

'''import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

data = pd.read_csv('vscode\\heart_disease.csv')
print(data.info())

print(data.isna().sum())
data.ffill(inplace=True)    #null values
print(data.isna().sum())

Gn=LabelEncoder()
data['Gender']=Gn.fit_transform(data['Gender'])

Eh=LabelEncoder()
data['Exercise Habits']=Eh.fit_transform(data['Exercise Habits'])

Sm=LabelEncoder()   
data['Smoking']=Sm.fit_transform(data['Smoking'])

Fh=LabelEncoder()
data['Family Heart Disease']=Fh.fit_transform(data['Family Heart Disease'])

Db=LabelEncoder()
data['Diabetes']=Db.fit_transform(data['Diabetes'])

Hb=LabelEncoder()
data['High Blood Pressure']=Hb.fit_transform(data['High Blood Pressure'])

Ld=LabelEncoder()
data['Low HDL Cholesterol']=Ld.fit_transform(data['Low HDL Cholesterol'])

Hl=LabelEncoder()
data['High LDL Cholesterol']=Hl.fit_transform(data['High LDL Cholesterol'])

Ac=LabelEncoder()
data['Alcohol Consumption']=Ac.fit_transform(data['Alcohol Consumption'])

Sl=LabelEncoder()
data['Stress Level']=Sl.fit_transform(data['Stress Level'])

Sc=LabelEncoder()
data['Sugar Consumption']=Sc.fit_transform(data['Sugar Consumption'])

Hs=LabelEncoder()
data['Heart Disease Status']=Hs.fit_transform(data['Heart Disease Status'])

print(data.info())

x = data.drop('Heart Disease Status',axis=1)
y = data["Heart Disease Status"]

x1, x2, y1, y2 = train_test_split(x,y,test_size=0.2)

ak=RandomForestClassifier()

ak.fit(x1,y1)

test = ak.predict(x2)

print(accuracy_score(test,y2))

import joblib

joblib.dump(ak,"model.plk")
joblib.dump(Gn,"gender.plk")
joblib.dump(Eh,"exercise.plk")
joblib.dump(Sm,"smoking.plk")
joblib.dump(Fh,"FHD.plk")
joblib.dump(Db,"diabetes.plk")
joblib.dump(Hb,"highblood.plk")
joblib.dump(Ld,"Lowhd.plk")
joblib.dump(Hl,"Highld.plk")
joblib.dump(Ac,"alcohol.plk")
joblib.dump(Sl,"stress.plk")
joblib.dump(Sc,"sugar.plk")
joblib.dump(Hs,"heart.plk")

data3=pd.DataFrame({
    'Age':40,
    'Gender':Gn.fit_transform(['Male']),
    'Blood Pressure':150,
    'Cholesterol Level':210,
    'Exercise Habits':Eh.fit_transform(['High']),
    'Smoking':Sm.fit_transform(['yes']),
    'Family Heart Disease':Fh.fit_transform(['No']),
    'Diabetes':Db.fit_transform(['No']),
    'BMI':24.99159109,
    'High Blood Pressure':Hb.fit_transform(['No']),
    'Low HDL Cholesterol':Ld.fit_transform(['yes']),
    'High LDL Cholesterol':Hl.fit_transform(['No']),
    'Alcohol Consumption':Ac.fit_transform(['High']),
    'Stress Level':Sl.fit_transform(['Medium']),
    'Sleep Hours':7.030971433,
    'Sugar Consumption':Sc.fit_transform(['Low']),
    'Triglyceride Level':300,
    'Fasting Blood Sugar':100,
    'CRP Level':10.38125923,
    'Homocysteine Level':5.961958073,

}
)

at=ak.predict(data3)
print(at)
print(Hs.inverse_transform(at))
'''
'''
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

data = pd.read_csv('Student_Performance.csv')
print(data)
print(data.info())


print("null values")
print(data.isnull().sum())

print("duplicates")
print(data.duplicated().sum())
data.drop_duplicates(inplace=True)
print(data.duplicated().sum())

le=LabelEncoder()
data['Extracurricular Activities']=le.fit_transform(data['Extracurricular Activities'])

a = data.drop('Performance Index',axis=1)
b = data["Performance Index"]

xtr, xts, ytr, yts = train_test_split(a,b, test_size=0.2)

lr = LinearRegression()
lr.fit(xtr,ytr)

sam = lr.predict(xts)
print(sam)

print(r2_score(sam,yts))

import joblib

joblib.dump(le,"extra.plk")



data2=pd.DataFrame({
    'Hours Studied':7,
    'Previous Scores':78,
    'Extracurricular Activities':le.fit_transform(['yes']),
    'Sleep Hours':7,
    'Sample Question Papers Practiced':12
}
)

at=lr.predict(data2)
print(at)
'''
'''
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

data = pd.read_csv('House Price Prediction Dataset.csv')
print(data)
print(data.info())


print("null values")
print(data.isnull().sum())

print("duplicates")
print(data.duplicated().sum())



le=LabelEncoder()
data['Location']=le.fit_transform(data['Location'])

cd=LabelEncoder()
data['Condition']=cd.fit_transform(data['Condition'])

gr=LabelEncoder()
data['Garage']=gr.fit_transform(data['Garage'])

a = data.drop(['Price','Id'],axis=1)
b = data["Price"]

xtr, xts, ytr, yts = train_test_split(a,b, test_size=0.2)

lr = LinearRegression()
lr.fit(xtr,ytr)

mod= lr.predict(xts)
print(mod)

import joblib

joblib.dump(lr,"model.plk")
joblib.dump(le,"location.plk")
joblib.dump(cd,"condition.plk")
joblib.dump(gr,"garage.plk")



data2=pd.DataFrame({
    'Area':3590,
    'Bedrooms':2,
    'Bathrooms':2,
    'Floors':1,
    'YearBuilt':2000,
    'Location':le.fit_transform(['Urban']),
    'Condition':cd.fit_transform(['good']),
    'Garage':gr.fit_transform(['yes'])

}
)

at=lr.predict(data2)
print(at)
'''






import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

data = pd.read_csv('vscode\\diabetes_prediction_dataset.csv')
print(data.info())

print("null values")
print(data.isnull().sum())

print("duplicates")
print(data.duplicated().sum())
data.drop_duplicates(inplace=True)
print(data.duplicated().sum())

gn=LabelEncoder()
data['gender']=gn.fit_transform(data['gender'])

sm=LabelEncoder()
data['smoking_history']=sm.fit_transform(data['smoking_history'])

x = data.drop('diabetes',axis=1)
y = data["diabetes"]

x1, x2, y1, y2 = train_test_split(x,y,test_size=0.2)

ak=RandomForestClassifier()

ak.fit(x1,y1)

test = ak.predict(x2)

print(accuracy_score(test,y2))


import joblib

joblib.dump(ak,"mod.plk")
joblib.dump(gn,"gender.plk")
joblib.dump(sm,"smoking.plk")

data3=pd.DataFrame({
    'gender':gn.fit_transform(['Male']),
    'age':35,
    'hypertension':0,
    'heart_disease':1,
    'smoking_history':sm.fit_transform(['never']),
    'bmi':27.32,
    'HbA1c_level':4.8,
    'blood_glucose_level':140
})

at=ak.predict(data3)
print(at)



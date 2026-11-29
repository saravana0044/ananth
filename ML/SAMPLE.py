import pandas as pd

data = pd.read_csv('vscode\\BreastCancer.csv')
print(data)

data1 = data.drop('Id',axis=1)
print(data1)

x = data1.drop('Class',axis=1)
y = data1['Class']

from sklearn.model_selection import train_test_split

xtrain, xtest, ytrain, ytest = train_test_split(x,y,test_size=0.2)

from sklearn.ensemble import RandomForestClassifier
import joblib
rf = RandomForestClassifier()
rf.fit(xtrain,ytrain)

prd=rf.predict(xtest)
print(prd)

from sklearn.metrics import accuracy_score
print(accuracy_score(prd,ytest))
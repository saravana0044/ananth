import pandas as pd

#series
a=[10,20,30,40,50]
print(a)

b=pd.Series(a)
print(b)

#dataframe
a={"name":['ananth','bala','saravana'],
   'age':[27,36,23],
   'city':['svg','pmk','kmp']}
print(a)

b=pd.DataFrame(a)
print(b)

print(b.info())
print(b.describe())
print(b.ndim)

b.to_excel('data.xlsx',index=False)
b.to_csv('data.csv',index=False)

c= pd.read_csv('air_space.csv')
print(c)
print(c['Customer Type'])
print(c.head())
print(c.tail())

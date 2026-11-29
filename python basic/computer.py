import pandas as pd
import matplotlib.pyplot as plt

c = pd.read_csv('vscode\\supermarket.csv')

count = c['Product line']
count1 = c['Rating']

plt.pie(count1, labels=count)

plt.xlabel("Product line")
plt.ylabel("Rating")
plt.title("Supermarket Product Line by Rating")

plt.show()

count = c['Customer type']
count1 = c['gross income']

plt.bar(count,count1)

plt.xlabel("Customer type")
plt.ylabel("Gross Income")
plt.title("Supermarket Gross Income by Customer Type")

plt.show()

count = c['Gender']
count1 = c['gross income']

plt.scatter(count,count1)

plt.xlabel("Gender")
plt.ylabel("Gross Income")
plt.title("Supermarket Gross Income by Gender")

plt.show()

count=c['Payment']
count1=c['gross income']

plt.plot(count1,count)

plt.xlabel("Payment")
plt.ylabel("Gross income")
plt.title("Supermarket Gross Income by Gender")
plt.show()

count=c['Branch']
count1=c['gross income']

plt.pie(count1,labels=count)

plt.xlabel("Branch")
plt.ylabel("Gross income")
plt.title("Supermarket Gross Income by Gender")
plt.show()


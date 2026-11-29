'''
import pandas as pd
import string
import nltk
from nltk.corpus import stopwords


nltk.download('stopwords')

file_path = r"sentiment analysis.csv"


try:
    review = pd.read_csv(file_path, encoding="utf-8")
except UnicodeDecodeError:
    review = pd.read_csv(file_path, encoding="cp1252")
review.dropna(inplace=True)
print(len(review))
stop_words=set(stopwords.words('english'))


def word_clean(text): 
    text=text.lower() 
    text=text.translate(str.maketrans('','',string.punctuation))
    tokens=text.split()
    tokens=[word for word in tokens if word not in stopwords.words('english')]
    return " ".join(tokens) 

review['clean_text']=review['text'].apply(word_clean)    
print(review['clean_text'])                  
'''


import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split


data = pd.read_csv('sentiment analysis.csv',encoding="latin1")



data = data.dropna(subset=["text", "sentiment"])

x = data["text"]
y = data["sentiment"]


X_train, X_test, y_train, y_test = train_test_split( x, y, test_size=0.2)


vectorizer = CountVectorizer()

X_train = vectorizer.fit_transform(X_train)
X_test = vectorizer.transform(X_test)


model = MultinomialNB()


model.fit(X_train, y_train)


prediction = model.predict(X_test)

print("Actual   :", y_test.values)
print("Predicted:", prediction)


new_text = [" What did you get?  My day is alright.. haven`t done anything yet. leaving soon to my stepsister though!"]

new_X = vectorizer.transform(new_text)

prediction = model.predict(new_X)

print("New Text Prediction:", prediction[0])

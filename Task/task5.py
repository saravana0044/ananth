import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score,classification_report



data = pd.read_csv('english_fake_news_2212.csv')

print(data.info())


data = data.dropna(subset=["body_text", "label"])

x = data["body_text"]
y = data["label"]


X_train, X_test, y_train, y_test = train_test_split(x,y,test_size=0.2)


model = Pipeline([
    
    
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        stop_words="english"
    )),

    ("classifier", MultinomialNB())
])


model.fit(X_train, y_train)



y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("\n==============================")
print("    ENGLISH FAKE NEWS   ")
print("==============================")

print("\nModel Accuracy:", round(accuracy * 100, 2),"%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))




while True:

    text = input("\nEnter News (or type 'exit' to stop): ")

    if text.lower() == "exit":
        print("\nProgram stopped.")
        break

    prediction = model.predict([text])[0]

    if prediction == "fake":
        print("Result: REAL")
    else:
        print("Result: FAKE")
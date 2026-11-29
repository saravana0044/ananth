'''import pandas as pd
import matplotlib.pyplot as plt
import string
import nltk
from nltk.corpus import stopwords
from wordcloud import WordCloud

nltk.download('stopwords')

review=pd.read_csv('amazon_reviews.csv')
review.dropna(inplace=True)
print(len(review))

def word_clean(text):
    text=text.lower() 
    text=text.translate(str.maketrans('','',string.punctuation))
    tokens=text.split()
    tokens=[word for word in tokens if word not in stopwords.words('english')]
    return " ".join(tokens)

review['clean_text']=review['reviewText'].apply(word_clean)     
print(review['clean_text']) 

real=" ".join(review[review['']==1]['clean_text'])
fake=" ".join(review[review['reviewerID']==0]['clean_text'])
`   
realwc=WordCloud(width=800,height=400,background_color="black",colormap="Reds").generate(real)
fakewc=WordCloud(width=800,height=400,background_color="white",colormap="Reds").generate(fake)

plt.subplot(1,2,1)
plt.imshow(realwc)
plt.subplot(1,2,2)
plt.imshow(fakewc)
plt.tight_layout()
plt.show()
'''

'''
import nltk

nltk.download('punkt_tab')

from nltk.tokenize import word_tokenize

text = "Python is easy to learn."

words = word_tokenize(text)

print(words)





from nltk.tokenize import sent_tokenize

text = "Python is easy to learn. NLTK is useful for NLP."

sentences = sent_tokenize(text)

print(sentences)



from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

words = ["playing", "played", "plays", "studies"]

for word in words:
    print(word, "-", stemmer.stem(word))




# nltk.download("averaged_perceptron_tagger_eng")

from nltk.tokenize import word_tokenize

text = "Python is easy to learn."

words = word_tokenize(text)

tags = nltk.pos_tag(words)

print(tags)





from nltk.corpus import stopwords

stop_words = set(stopwords.words("english"))

words = ["The", "student", "is", "learning", "Python"]

filtered = [
    word for word in words
    if word.lower() not in stop_words
]

print(filtered)
'''
'''

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

texts = [
    "The food is delicious",
    "This meal tastes very good",
    "The food is terrible",
    "This meal tastes very bad"
]

labels = [
    "True",
    "True",
    "False",
    "False"
]


vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)


model = MultinomialNB()
model.fit(X, labels)


new_text = ["The food is bad"]

new_X = vectorizer.transform(new_text)

prediction = model.predict(new_X)

print("Prediction:", prediction[0])

'''

import pandas as pd

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split


data = pd.read_csv('english_fake_news_2212.csv')

print(data.info())  


data = data.dropna(subset=["body_text", "label"])

x = data["body_text"]
y = data["label"]


X_train, X_test, y_train, y_test = train_test_split( x, y, test_size=0.2)


vectorizer = CountVectorizer()

X_train = vectorizer.fit_transform(X_train)
X_test = vectorizer.transform(X_test)


model = MultinomialNB()


model.fit(X_train, y_train)


prediction = model.predict(X_test)

print("Actual   :", y_test.values)
print("Predicted:", prediction)


new_text = ["Doctor advise is bad"]

new_X = vectorizer.transform(new_text)

prediction = model.predict(new_X)

print("New Text Prediction:", prediction[0])


#speech to text program

import speech_recognition as sr

def transcribe_speech():
    
    recognizer = sr.Recognizer()

    
    with sr.Microphone() as source:
        print("Adjusting for ambient background noise... Please wait.")
       
        recognizer.adjust_for_ambient_noise(source, duration=1)
        
        print("\nMicrophone is live! Speak now...")
       
        audio_data = recognizer.listen(source)
        print("Processing your voice translation...")

        try:
           
            text = recognizer.recognize_google(audio_data)
            print(f"\nTranscription: {text}")
            
        except sr.UnknownValueError:
            print("Could not understand the audio. Please speak clearly.")
        except sr.RequestError as e:
            print(f"Could not request results from the recognition service; {e}")

if __name__ == "__main__":
    transcribe_speech()
 
   # text to sppech program 

import os
from gtts import gTTS

def text_to_speech_cloud(text, output_filename="output.mp3"):
    
    tts = gTTS(text=text, lang='en', slow=False)
    
    
    tts.save(output_filename)
    print(f"Audio successfully saved to {output_filename}")
    
    # Automatically play the file (optional)
    # On Windows: os.system("start output.mp3")
    # On macOS: os.system("afplay output.mp3")
    # On Linux: os.system("xdg-open output.mp3")

if __name__ == "__main__":
    sample_text = "Welcome back! This text is being converted to spoken audio using Python."
    text_to_speech_cloud(sample_text)
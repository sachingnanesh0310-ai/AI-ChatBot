import json
import random
import pickle
import numpy as np
import nltk

from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

lemmatizer = WordNetLemmatizer()

nltk.download('punkt')
nltk.download('wordnet')

# Load intents
with open('intents.json') as file:
    data = json.load(file)

training_sentences = []
training_labels = []
labels = []

for intent in data['intents']:
    for pattern in intent['patterns']:
        training_sentences.append(pattern)
        training_labels.append(intent['tag'])

    if intent['tag'] not in labels:
        labels.append(intent['tag'])

# Convert text to vectors
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(training_sentences)

# Train model
model = MultinomialNB()
model.fit(X, training_labels)

# Save model
pickle.dump(model, open('chatbot_model.pkl', 'wb'))
pickle.dump(vectorizer, open('words.pkl', 'wb'))
pickle.dump(labels, open('classes.pkl', 'wb'))

print("Model trained successfully!")
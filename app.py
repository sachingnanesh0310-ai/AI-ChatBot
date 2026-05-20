from flask import Flask, render_template, request, jsonify
import pickle
import json
import random

app = Flask(__name__)

# Load model
model = pickle.load(open('chatbot_model.pkl', 'rb'))
vectorizer = pickle.load(open('words.pkl', 'rb'))

# Load intents
with open('intents.json') as file:
    intents = json.load(file)

def get_response(message):
    message_vector = vectorizer.transform([message])

    prediction = model.predict(message_vector)[0]

    for intent in intents['intents']:
        if intent['tag'] == prediction:
            return random.choice(intent['responses'])

    return "Sorry, I didn't understand that."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_message = request.form["msg"]
    response = get_response(user_message)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
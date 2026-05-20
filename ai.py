# AI Chatbot using Flask + Rule-Based NLP
# Install:
# pip install flask scikit-learn nltk

from flask import Flask, request, jsonify, render_template_string
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

app = Flask(__name__)

# Predefined chatbot training data
training_data = {
    "hello": "Hello! How can I help you today?",
    "hi": "Hi there! Welcome to our website.",
    "what is your name": "I am an AI-powered chatbot.",
    "how are you": "I am functioning perfectly!",
    "services": "We provide AI and web development services.",
    "contact": "You can contact us at support@example.com",
    "bye": "Goodbye! Have a great day.",
    "pricing": "Our pricing depends on the project requirements.",
    "location": "We operate globally through online services.",
    "help": "Sure! Ask me anything related to our services."
}

questions = list(training_data.keys())
answers = list(training_data.values())

# Convert text into vectors
vectorizer = CountVectorizer().fit_transform(questions)
vectors = vectorizer.toarray()

# Chatbot response function
def chatbot_response(user_input):
    user_vector = CountVectorizer().fit(questions + [user_input]).transform(questions + [user_input]).toarray()

    similarity = cosine_similarity([user_vector[-1]], user_vector[:-1])
    index = np.argmax(similarity)

    if similarity[0][index] > 0.3:
        return answers[index]
    else:
        return "Sorry, I didn't understand that. Please try again."

# HTML Frontend
html_page = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Chatbot</title>
    <style>
        body {
            font-family: Arial;
            background: #f4f4f4;
            display: flex;
            justify-content: center;
            margin-top: 50px;
        }

        .chat-container {
            width: 400px;
            background: white;
            border-radius: 10px;
            box-shadow: 0px 0px 10px gray;
            overflow: hidden;
        }

        .chat-header {
            background: #007bff;
            color: white;
            padding: 15px;
            text-align: center;
            font-size: 20px;
        }

        .chat-box {
            height: 400px;
            padding: 10px;
            overflow-y: auto;
        }

        .user, .bot {
            margin: 10px 0;
            padding: 10px;
            border-radius: 8px;
        }

        .user {
            background: #d1e7dd;
            text-align: right;
        }

        .bot {
            background: #f8d7da;
            text-align: left;
        }

        .input-area {
            display: flex;
            border-top: 1px solid #ccc;
        }

        input {
            flex: 1;
            padding: 10px;
            border: none;
            outline: none;
        }

        button {
            padding: 10px 20px;
            border: none;
            background: #007bff;
            color: white;
            cursor: pointer;
        }

        button:hover {
            background: #0056b3;
        }
    </style>
</head>
<body>

<div class="chat-container">
    <div class="chat-header">AI Chatbot</div>

    <div class="chat-box" id="chat-box"></div>

    <div class="input-area">
        <input type="text" id="user-input" placeholder="Type a message...">
        <button onclick="sendMessage()">Send</button>
    </div>
</div>

<script>
    async function sendMessage() {
        let inputField = document.getElementById("user-input");
        let message = inputField.value;

        if(message.trim() === "") return;

        let chatBox = document.getElementById("chat-box");

        chatBox.innerHTML += `<div class="user">${message}</div>`;

        let response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({message: message})
        });

        let data = await response.json();

        chatBox.innerHTML += `<div class="bot">${data.reply}</div>`;

        inputField.value = "";
        chatBox.scrollTop = chatBox.scrollHeight;
    }
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html_page)

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"].lower()
    response = chatbot_response(user_message)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)

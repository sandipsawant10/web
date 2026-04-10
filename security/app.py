from flask import Flask, request, jsonify, render_template
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

app = Flask(__name__, template_folder='.')

texts = [
    "login user password",
    "buy product online",
    "normal request",
    "SELECT * FROM users",
    "' OR 1=1 --",
    "<script>alert()</script>"
]

labels = ["safe", "safe", "safe", "attack", "attack", "attack"]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    text = request.json["text"]
    pred = model.predict(vectorizer.transform([text]))[0]
    return jsonify({"status": "Attack Detected" if pred == "attack" else "Safe"})

app.run(debug=True)
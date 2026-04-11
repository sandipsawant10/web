from flask import Flask, request, jsonify, render_template
import pickle

app = Flask(__name__, template_folder='.')

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))


@app.route('/')
def home():
    return render_template('index.html')

@app.route("/predict", methods=["POST"])
def predict():
    message = request.json.get("message", "")
    pred = model.predict(vectorizer.transform([message]))[0]

    return jsonify({
        "message": message,
        "result": "Spam" if pred == "spam" else "Not Spam"
    })

app.run(debug=True)
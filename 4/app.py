from flask import Flask, request, jsonify, render_template
import tensorflow as tf
import numpy as np
import os

app = Flask(__name__, template_folder='.')

MODEL_PATH = "chatbot_model.h5"


training_samples = [
    ("hello", "greeting"),
    ("hi", "greeting"),
    ("hey", "greeting"),
    ("bye", "goodbye"),
    ("see you later", "goodbye"),
    ("what is your name", "identity"),
    ("who are you", "identity"),
    ("how are you", "wellbeing"),
]

labels = ["greeting", "goodbye", "identity", "wellbeing"]


def tokenize(text):
    return text.lower().split()

vocabulary = sorted(list(set(
    word for text, _ in training_samples for word in tokenize(text)
)))

def text_to_vector(text):
    tokens = tokenize(text)
    return np.array([1 if word in tokens else 0 for word in vocabulary])


X = np.array([text_to_vector(text) for text, _ in training_samples])

y = np.array([
    [1 if label == sample_label else 0 for label in labels]
    for _, sample_label in training_samples
])


def create_model():
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(16, activation="relu", input_shape=(len(vocabulary),)),
        tf.keras.layers.Dense(8, activation="relu"),
        tf.keras.layers.Dense(len(labels), activation="softmax")
    ])

    model.compile(
        optimizer="adam",
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )

    return model


def load_or_train_model():
    if os.path.exists(MODEL_PATH):
        print("📦 Loading saved model...")
        return tf.keras.models.load_model(MODEL_PATH)

    print("🧠 Training new model...")
    model = create_model()
    model.fit(X, y, epochs=200, verbose=0)

    model.save(MODEL_PATH)
    print("✅ Model trained and saved")

    return model

model = load_or_train_model()


def predict_intent(text):
    vector = text_to_vector(text)
    prediction = model.predict(np.array([vector]), verbose=0)

    index = np.argmax(prediction)
    confidence = float(np.max(prediction))

    return labels[index], confidence


def generate_response(intent, confidence):
    if confidence < 0.5:
        return "I'm not sure I understand 🤔"

    responses = {
        "greeting": "Hello! 👋",
        "goodbye": "Goodbye! 👋",
        "identity": "I am a TensorFlow chatbot 🤖",
        "wellbeing": "I'm doing great! 😄"
    }

    return responses.get(intent, "I didn't understand that.")


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")

    intent, confidence = predict_intent(user_message)
    reply = generate_response(intent, confidence)

    return jsonify({
        "reply": reply,
        "intent": intent,
        "confidence": round(confidence, 2)
    })

if __name__ == "__main__":
    app.run(debug=True)
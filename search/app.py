from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__, template_folder='.')

products = [
    "Laptop electronics",
    "Smartphone electronics",
    "Headphones electronics",
    "Shirt clothing",
    "Jeans clothing",
    "Jacket clothing"
]

vectorizer = TfidfVectorizer()
tfidf = vectorizer.fit_transform(products)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    query = request.json["query"]
    sim = cosine_similarity(vectorizer.transform([query]), tfidf)[0]

    top = sorted(range(len(sim)), key=lambda i: sim[i], reverse=True)[:3]
    return jsonify([products[i] for i in top])

app.run(debug=True)
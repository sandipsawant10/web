from flask import Flask, request, jsonify, render_template
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__, template_folder='.')

products = [
    "Laptop electronics",
    "Phone electronics",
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

@app.route('/recommend', methods=['POST'])
def recommend():
    index = request.json["id"] 
    sim = cosine_similarity(tfidf[index], tfidf)[0]

    result = sorted(list(enumerate(sim)), key=lambda x: x[1], reverse=True)[1:4]

    return jsonify([products[i[0]] for i in result])

app.run(debug=True)
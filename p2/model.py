import pandas as pd
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split

# load data
data = pd.read_csv("./dataset.txt", sep="\t", names=["label", "message"])

# vectorize
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(data["message"])
y = data["label"]

# split + train
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = MultinomialNB().fit(X_train, y_train)

# save
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model saved")
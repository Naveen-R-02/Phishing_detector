import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.model_selection import train_test_split

from sklearn.naive_bayes import MultinomialNB

from sklearn.metrics import accuracy_score, confusion_matrix

import joblib


# LOAD DATASET

data = pd.read_csv("emails.csv")


# FEATURES AND LABELS

X = data["text"]

y = data["label"]


# TEXT VECTORIZATION

vectorizer = TfidfVectorizer()

X_vectorized = vectorizer.fit_transform(X)


# SPLIT DATA

X_train, X_test, y_train, y_test = train_test_split(

    X_vectorized,
    y,
    test_size=0.2,
    random_state=42

)


# TRAIN MODEL

model = MultinomialNB()

model.fit(X_train, y_train)


# PREDICTIONS

predictions = model.predict(X_test)


# EVALUATION

accuracy = accuracy_score(y_test, predictions)

matrix = confusion_matrix(y_test, predictions)

print("Accuracy:", accuracy)

print("Confusion Matrix:")

print(matrix)


# SAVE MODEL

joblib.dump(model, "phishing_model.pkl")

joblib.dump(vectorizer, "vectorizer.pkl")

print("Model trained successfully.")
from flask import Flask, render_template, request

import joblib


app = Flask(__name__)


# LOAD MODEL

model = joblib.load("phishing_model.pkl")

vectorizer = joblib.load("vectorizer.pkl")


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = ""

    if request.method == "POST":

        email_text = request.form["email"]

        transformed_text = vectorizer.transform([email_text])

        result = model.predict(transformed_text)[0]

        if result == "phishing":

            prediction = "⚠ PHISHING EMAIL"

        else:

            prediction = "✅ SAFE EMAIL"

    return render_template(

        "index.html",

        prediction=prediction

    )


if __name__ == "__main__":
    app.run(debug=True)
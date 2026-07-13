from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import joblib
from feature_extraction import extract_features

app = Flask(__name__)
CORS(app)

model = joblib.load("phishing_model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    url = request.form["url"]

    features = extract_features(url)
    analysis = {
    "URL Length": len(url),
    "Contains Login": "Yes" if "login" in url.lower() else "No",
    "Contains Verify": "Yes" if "verify" in url.lower() else "No",
    "Uses HTTPS": "Yes" if url.startswith("https") else "No",
    "Contains IP": "Yes" if any(char.isdigit() for char in url) else "No"
}

    prediction = model.predict([features])[0]

    confidence = model.predict_proba([features])[0]

    if prediction == 1:
        result = "🚨 Phishing Website"
        score = round(confidence[1] * 100, 2)
    else:
        result = "✅ Legitimate Website"
        score = round(confidence[0] * 100, 2)

    return render_template(
    "result.html",
    url=url,
    result=result,
    confidence=score,
    analysis=analysis
)
@app.route("/api/predict", methods=["POST"])
def api_predict():

    data = request.get_json()

    url = data["url"]

    features = extract_features(url)

    prediction = model.predict([features])[0]

    confidence = model.predict_proba([features])[0]

    if prediction == 1:

        result = "Phishing"

        score = round(confidence[1]*100,2)

    else:

        result = "Legitimate"

        score = round(confidence[0]*100,2)

    return jsonify({

        "prediction":result,

        "confidence":score

    })

if __name__ == "__main__":
    app.run(debug=True)
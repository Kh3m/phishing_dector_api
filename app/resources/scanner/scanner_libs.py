
import joblib

from app.libs.paths import MODEL_PATH, VECTORIZER_PATH

# Load at startup
model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)


def predict_url(url: str) -> dict:
    vec = vectorizer.transform([url])
    pred = model.predict(vec)[0]
    probability = model.predict_proba(vec)[0][1]  # phishing probability

    return {
        "url": url,
        "prediction": True if pred == 1 else False,
        "confidence": float(probability)
    }
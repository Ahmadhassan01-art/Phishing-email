"""Backend: serves the web page and classifies emails. Email text is never stored or logged."""
from pathlib import Path
import joblib
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, model_validator
from email_preprocessing import combine

HERE = Path(__file__).parent
model = joblib.load(HERE / "phishing_model.joblib")
vectorizer, classifier = model.named_steps["tfidf"], model.named_steps["clf"]
terms = vectorizer.get_feature_names_out()
app = FastAPI(title="Phishing Email Security System")

class Email(BaseModel):
    subject: str = Field("", max_length=300)
    body: str = Field("", max_length=20000)

    @model_validator(mode="after")
    def not_empty(self):
        if not (self.subject.strip() or self.body.strip()):
            raise ValueError("Enter a subject or a message.")
        return self

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(email: Email):
    text = combine(email.subject, email.body)
    vector = vectorizer.transform([text])
    if vector.nnz == 0:                       # nothing the model has seen before
        return {"label": "unknown", "words": []}
    phishing = int(model.predict([text])[0]) == 1
    # contribution of each term = TF-IDF value x model weight, towards the chosen class
    score = vector.data * classifier.coef_[0][vector.indices] * (1 if phishing else -1)
    words = [str(terms[vector.indices[i]]) for i in score.argsort()[::-1][:6] if score[i] > 0]
    return {"label": "phishing" if phishing else "legitimate", "words": words}

@app.get("/")
def home():
    return FileResponse(HERE / "static" / "index.html")

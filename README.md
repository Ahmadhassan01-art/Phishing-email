# Phishing Email Security System (Group # 11)
FastAPI backend (`main.py`), web page (`static/index.html`), trained model (TF-IDF + Linear SVM).
Use Python 3.12.

## Run on your computer
    pip install -r requirements.txt
    uvicorn main:app
Open http://127.0.0.1:8000

## Test
    pip install pytest httpx
    pytest

## Deploy free on Render
1. Upload everything in this folder (keep the `static` folder) to a GitHub repository.
2. On render.com choose New > Web Service and select the repository.
3. Language: Python 3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add environment variable PYTHON_VERSION = 3.12.8, choose the Free instance, and deploy.

A free service sleeps after 15 minutes without visitors, so open it a minute before your demo.

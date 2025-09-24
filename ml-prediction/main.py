from fastapi import FastAPI
from kafka_consumer import start_consumer

app = FastAPI(title="ML Prediction Service")

@app.on_event("startup")
def startup_event():
    import threading
    thread = threading.Thread(target=start_consumer, daemon=True)
    thread.start()

@app.get("/health")
def health():
    return {"status": "ml service running"}

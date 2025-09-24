from fastapi import FastAPI, Request
import json
from adapters.gitlab_adapter import GitLabAdapter
from kafka_producer import send_to_kafka

app = FastAPI(title="Data Collector Service")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/webhook/gitlab")
async def gitlab_webhook(request: Request):
    payload = await request.json()
    adapter = GitLabAdapter()
    normalized = adapter.normalize(payload)
    send_to_kafka("devops.events.raw", normalized)
    return {"status": "event received"}

from fastapi import FastAPI
from api.debt import router as debt_router

app = FastAPI(title="Dashboard Backend")
app.include_router(debt_router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "dashboard backend ok"}

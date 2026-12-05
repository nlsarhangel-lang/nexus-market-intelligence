from fastapi import FastAPI

app = FastAPI(
    title="NEXUS Market Intelligence",
    description="Independent market research platform",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "project": "NEXUS",
        "version": "0.1.0",
        "status": "online",
        "message": "Market Intelligence System"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

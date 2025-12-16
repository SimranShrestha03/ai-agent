from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="AI Engineer Winter Project")

app.include_router(router)

@app.get("/")
def root():
    return {"status": "AI backend running"}

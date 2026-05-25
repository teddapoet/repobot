from fastapi import FastAPI

app = FastAPI(title="repobot")

@app.get("/health")
def health():
    return {"status": "ok"}
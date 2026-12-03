from fastapi import FastAPI

app = FastAPI(title="Habit Tracker API")

@app.get("/health")
def health():
    return {"status": "ok"}
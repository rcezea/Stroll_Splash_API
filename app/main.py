from fastapi import FastAPI

app = FastAPI(
    title="Stroll Splash API",
    description="Stroll Splash API is used for handling dynamic splash screens.",
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Stroll Splash API",
    }

@app.get("/health")
def health():
    return {"status": "ok"}

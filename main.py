import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from core.pipeline import run_pipeline
from db import save_post, get_history

app = FastAPI()


# ---------- UI ----------
@app.get("/", response_class=HTMLResponse)
def home():
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return f.read()


# ---------- API ----------
class Request(BaseModel):
    topic: str
    username: str


@app.post("/generate")
def generate(req: Request):
    result = run_pipeline(req.topic)
    save_post(req.username, req.topic, result)
    return {"content": result}


@app.get("/history/{username}")
def history(username: str):
    return {"history": get_history(username)}


# ---------- IMPORTANT FOR RENDER ----------
if __name__ == "__main__":
    import uvicorn

    port = int(os.environ.get("PORT", 8000))

    uvicorn.run(app, host="0.0.0.0", port=port)

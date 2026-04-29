from fastapi import FastAPI
from agent.pipeline import run_review

app = FastAPI(title="AI Code Review Agent")

@app.get("/")
def root():
    return {"status": "Agent running"}

@app.post("/review")
def review_code(code: str):
    result = run_review(code)
    return {"review": result}

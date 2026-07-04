from fastapi import FastAPI

app = FastAPI(title="AI API Skeleton")

@app.get("/")
def health_check():
    return {"status": "healthy", "message": "API is up!"}

@app.post("/api/summarize")
async def summarize_text():
    pass
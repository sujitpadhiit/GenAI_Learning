from fastapi import FastAPI
from openai import BaseModel

class HealthResponse(BaseModel):
    status: str
    message: str

app = FastAPI(
    title="Prompt Advisor API",
    description="API for advising on prompt engineering techniques.",
    version="1.0.0"
)
@app.get("/health", response_model=HealthResponse, tags=["health"])
def health():
    """
    Health check endpoint.
    Returns: "OK"
    """
    return status = "OK", message = "Health Check Passed"
@app.post("/api/v1/analyze", tags= [analyze])
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="

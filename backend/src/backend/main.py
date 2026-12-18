from fastapi import FastAPI
from backend.api.routes.documents import router as documents_router
from backend.api.routes.chat import router as chat_router

app = FastAPI(
    title="AI Document Assistant")

app.include_router(documents_router,prefix = '/documents',tags=["Documents"])
app.include_router(chat_router,prefix="/chat",tags = ["chat"])

@app.get("/")
async def root():
    return {
        "message": "AI Document Assistant API is running"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }

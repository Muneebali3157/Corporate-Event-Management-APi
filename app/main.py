
from fastapi import FastAPI
from app.routes import router as event_router

app = FastAPI(
    title="Corporate Event Management API",
    description="API for managing corporate events",
    version="1.0.0"
)

# Register Event Routes
app.include_router(event_router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Corporate Event Management API"
    }

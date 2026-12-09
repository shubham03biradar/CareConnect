
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from app.database import engine

app = FastAPI(
    title="CareConnect API",
    description="Backend API for the CareConnect application",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "CareConnect API is running",
        "status": "success"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/db-health")
def db_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception as e:
        print("Database connection error:", e)
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )
from app.routes.auth import router as auth_router
app.include_router(auth_router)
from app.routes.requests import router as requests_router
app.include_router(requests_router)
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.db.session import engine


app = FastAPI(
    title="SupplyChain Sentinel API",
    description="AI-powered multi-agent supply chain intelligence platform.",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to SupplyChain Sentinel API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/health/db")
def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "connected",
            "database": "supplychain_sentinel",
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed. Check backend configuration.",
        )
"""FastAPI + SQLAlchemy application"""
from fastapi import FastAPI
import uvicorn

from routers import users


# App setup
app = FastAPI(
    title="FastAPI + SQLAlchemy",
    description="A RESTful API for user management",
    version="0.1.0"
)

# Include routers
app.include_router(users.router)


@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Welcome to FastAPI + SQLAlchemy API",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

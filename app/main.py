from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from .database import Base, engine
from app.routers import auth_router, medical_router
import logging

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app with OpenAPI security scheme
app = FastAPI(
    title="Medical Image Detection API",
    description="AI-powered medical image analysis using Google Gemini",
    version="1.0.0",
    openapi_extra={
        "components": {
            "securitySchemes": {
                "bearerAuth": {
                    "type": "http",
                    "scheme": "bearer",
                    "bearerFormat": "JWT",
                    "description": "Enter your JWT token obtained from /auth/login"
                }
            }
        }
    }
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change this to specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(medical_router)

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "Medical Image Detection API"}

# Root endpoint
@app.get("/")
def root():
    return {
        "message": "Welcome to Medical Image Detection API",
        "docs": "/docs",
        "health": "/health"
    }

# Exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logging.error(f"Global exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

import uvicorn
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse


# Database & models
from database.db import Base, engine
from models.corpus import Corpus
from routes.corpus import corpus_router
# ==========================================================
# 🚀 Initialize FastAPI App
# ==========================================================
app = FastAPI(title="Sentimental Analysis API", version="1.0.0")



# ==========================================================
# 🌐 CORS Middleware
# ==========================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # Allow all origins (adjust for production)
    allow_credentials=True,
    allow_methods=["*"],        # Allow all methods
    allow_headers=["*"],        # Allow all headers
)


# ==========================================================
# 🧵 Routers
# ==========================================================
# app.include_router(auth_router, prefix="/api/v1")
app.include_router(corpus_router, prefix="/api/v1")

# ==========================================================
# 🧱 Create Database Tables
# ==========================================================
Base.metadata.create_all(engine)

# ==========================================================
# ▶️ Entry Point
# ==========================================================
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
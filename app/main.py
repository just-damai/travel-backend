from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.translate import router as translate_router

app = FastAPI(title="Travel Translator API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(translate_router, prefix="/api/v1")

app.mount("/", StaticFiles(directory="static", html=True), name="static")
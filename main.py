from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Load every SQLAlchemy model before the application handles its first query,
# so string-based relationships can be resolved by the mapper registry.
import app.database.models  # noqa: F401
from app.core.config import settings
from app.features.auth.router import router as auth_router


app = FastAPI(
    title="IraniPass API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization", "X-CSRF-Token"],
    expose_headers=["X-CSRF-Token"],
)


# ==========================================================
# Routers
# ==========================================================

app.include_router(auth_router)


# ==========================================================
# Root
# ==========================================================

@app.get("/")
def root():

    return {
        "message": "IraniPass API is running."
    }

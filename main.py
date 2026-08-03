from fastapi import FastAPI

from app.features.auth.router import router as auth_router


app = FastAPI(
    title="IraniPass API",
    version="1.0.0",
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
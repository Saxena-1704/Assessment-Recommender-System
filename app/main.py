# main.py

from fastapi import FastAPI

from app.routes import router


# ============================================
# CREATE FASTAPI APP
# ============================================

app = FastAPI(
    title="SHL Assessment Recommendation API",
    version="1.0.0"
)


# ============================================
# REGISTER ROUTES
# ============================================

app.include_router(router)


# ============================================
# ROOT ENDPOINT
# ============================================

@app.get("/")
def root():

    return {
        "message": "SHL Assessment Recommendation API Running"
    }
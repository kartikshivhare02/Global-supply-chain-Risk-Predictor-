import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from backend.app.core.config import settings
from backend.app.api.v1.router import api_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="""
    ## Global Supply Chain Risk Predictor - Production API
    
    Predicts shipment disruptions, evaluates supplier multi-criteria risk (AHP),
    forecasts inventory stockouts, computes exact TreeSHAP feature attributions,
    runs Digital Twin What-If stress simulations, and provides an AI RAG Copilot.
    """,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Mount Static Files
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API v1 Router
app.include_router(api_router)

@app.get("/dashboard", tags=["UI"])
def serve_dashboard():
    dashboard_path = os.path.join(static_dir, "dashboard.html")
    if os.path.exists(dashboard_path):
        return FileResponse(dashboard_path)
    return {"message": "Dashboard UI file not found"}

@app.get("/health", tags=["System"])
def health_check():
    return {
        "status": "HEALTHY",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "environment": settings.ENVIRONMENT,
        "ml_models": {
            "disruption_classifier": "v1.0.0-xgb",
            "explainability_engine": "TreeSHAP-0.54",
            "supplier_scorer": "AHP-MCDM-v1",
            "inventory_forecaster": "ARIMA/Prophet-Lag-v1"
        }
    }

@app.get("/", tags=["System"])
def root_redirect():
    from fastapi.responses import RedirectResponse
    return RedirectResponse(url="/dashboard")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)

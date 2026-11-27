from fastapi import APIRouter
from backend.app.api.v1.endpoints import (
    shipments,
    suppliers,
    inventory,
    simulation,
    signals,
    copilot
)

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(shipments.router)
api_router.include_router(suppliers.router)
api_router.include_router(inventory.router)
api_router.include_router(simulation.router)
api_router.include_router(signals.router)
api_router.include_router(copilot.router)


from fastapi import FastAPI
from app.routers.organization_router import router as organization_router
from app.routers.activity_router import router as activity_router
from app.routers.building_router import router as building_router
from app.api.error_handlers import register_exception_handlers
import uvicorn


app = FastAPI(title="Organization Directory API")

register_exception_handlers(app)

app.include_router(organization_router)
app.include_router(activity_router)
app.include_router(building_router)

if __name__ == "__main__":
    uvicorn.run("app.main:app", reload=True)
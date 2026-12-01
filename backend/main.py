from fastapi import FastAPI

from app.database import engine
from app.models import Base
from routers.registration import router as registrations_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Race Registration API")
app.include_router(registrations_router)
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine
from app.config import settings
from app.models import Base
from routers.registration import router as registrations_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Race Registration API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(registrations_router)
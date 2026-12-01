from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import RegistrationCreate, RegistrationResponse
from app.services.registration_service import RegistrationService

router = APIRouter(prefix="/registrations", tags=["registrations"])


@router.post("", response_model=RegistrationResponse, status_code=201)
def create_registration(
    payload: RegistrationCreate,
    db: Session = Depends(get_db),
) -> RegistrationResponse:
    try:
        service = RegistrationService(db)
        return service.create_registration(payload)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.exceptions import (
    RunnerAlreadyExistsException,
    UnsupportedRaceCategoryException,
)
from app.schemas import (
    RegistrationCreate,
    RegistrationResponse,
    RegistrationWebhookPayload,
)
from app.services.n8n import send_registration_webhook
from app.services.registration_service import RegistrationService

router = APIRouter(prefix="/registrations", tags=["Registrations"])


@router.post(
    "", response_model=RegistrationResponse, status_code=status.HTTP_201_CREATED
)
def create_registration(
    payload: RegistrationCreate,
    background_tasks: BackgroundTasks,
    db: Annotated[Session, Depends(get_db)],
) -> RegistrationResponse:
    try:
        service = RegistrationService(db)
        registration = service.create_registration(payload)
    except RunnerAlreadyExistsException as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e),
        ) from e
    except UnsupportedRaceCategoryException as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        ) from e

    webhook_payload = RegistrationWebhookPayload(
        registration_id=registration.id,
        runner_id=registration.runner_id,
        firstname=payload.firstname,
        lastname=payload.lastname,
        document_id=payload.document_id,
        phone_number=payload.phone_number,
        email=payload.email,
        category=registration.category,
        amount_in_cop=registration.amount_in_cop,
        tshirt_size=registration.tshirt_size,
        status=registration.status,
    )
    background_tasks.add_task(send_registration_webhook, webhook_payload)

    return RegistrationResponse.model_validate(registration)

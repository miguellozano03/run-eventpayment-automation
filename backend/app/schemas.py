from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, EmailStr

from app.models import RaceCategoryCode, RegistrationStatus


class RegistrationCreate(BaseModel):
    # Runner Info

    firstname: str
    lastname: str
    document_id: str
    birthday: date
    phone_number: str
    email: EmailStr

    # Emergency Info

    blood_type: str
    eps: str
    emergency_contact_name: str | None = None
    emergency_contact_phone: str | None = None

    # Registration
    tshirt_size: str
    category: RaceCategoryCode


class RegistrationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    runner_id: int
    category: RaceCategoryCode
    amount_in_cop: int
    tshirt_size: str
    bib_number: int | None = None
    status: RegistrationStatus
    created_at: datetime | None = None


class RegistrationWebhookPayload(BaseModel):
    registration_id: int
    runner_id: int
    firstname: str
    lastname: str
    document_id: str
    phone_number: str
    email: str
    category: str
    amount_in_cop: int
    tshirt_size: str
    status: RegistrationStatus

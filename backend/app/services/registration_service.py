from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.config import settings
from app.exceptions import (
    RunnerAlreadyExistsException,
    UnsupportedRaceCategoryException,
)
from app.models import RaceCategoryCode, Registration
from app.repositories.registration_repo import RegistrationRepository
from app.schemas import RegistrationCreate


class RegistrationService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repo = RegistrationRepository(db)

    def create_registration(self, payload: RegistrationCreate) -> Registration:
        runner = self.repo.get_runner_by_document(payload.document_id)

        if runner is not None:
            raise RunnerAlreadyExistsException("Runner already exists in the database")

        try:
            runner = self.repo.create_runner(
                {
                    "firstname": payload.firstname,
                    "lastname": payload.lastname,
                    "document_id": payload.document_id,
                    "birthday": payload.birthday,
                    "phone_number": payload.phone_number,
                    "email": payload.email,
                }
            )

            self.repo.upsert_information_info(
                runner_id=runner.id,
                data={
                    "blood_type": payload.blood_type,
                    "eps": payload.eps,
                    "emergency_contact_name": payload.emergency_contact_name,
                    "emergency_contact_phone": payload.emergency_contact_phone,
                },
            )

            if payload.category == RaceCategoryCode.FIVE_K:
                amount_to_cop = settings.PRICE_5K_COP
            elif payload.category == RaceCategoryCode.TEN_K:
                amount_to_cop = settings.PRICE_10K_COP
            else:
                raise UnsupportedRaceCategoryException("Select a valid race category")

            registration = self.repo.create_registration(
                runner_id=runner.id,
                category=payload.category,
                amount_in_cop=amount_to_cop,
                tshirt_size=payload.tshirt_size,
            )

            self.db.commit()
            self.db.refresh(registration)
            return registration
        except SQLAlchemyError:
            self.db.rollback()
            raise

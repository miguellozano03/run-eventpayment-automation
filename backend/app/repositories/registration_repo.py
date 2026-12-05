from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import (
    EmergencyInformation,
    PaymentEvent,
    RaceCategoryCode,
    Registration,
    Runner,
)


class RegistrationRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_runner_by_document(self, document_id: str) -> Runner | None:
        stmt = select(Runner).where(Runner.document_id == document_id)
        return self.db.scalars(stmt).first()

    def create_runner(self, data: dict) -> Runner:
        runner = Runner(**data)
        self.db.add(runner)
        self.db.flush()
        return runner

    def upsert_information_info(
        self, runner_id: int, data: dict
    ) -> EmergencyInformation:
        stmt = select(EmergencyInformation).where(
            EmergencyInformation.runner_id == runner_id
        )
        emergency = self.db.scalar(stmt)

        if emergency is None:
            emergency = EmergencyInformation(runner_id=runner_id, **data)
            self.db.add(emergency)
        else:
            for field, value in data.items():
                setattr(emergency, field, value)

        self.db.flush()
        return emergency

    def create_registration(
        self,
        runner_id: int,
        category: RaceCategoryCode,
        amount_in_cop: int,
        tshirt_size: str,
    ):
        registration = Registration(
            runner_id=runner_id,
            category=category,
            amount_in_cop=amount_in_cop,
            tshirt_size=tshirt_size,
        )
        self.db.add(registration)
        self.db.flush()
        return registration

    def create_payment_event(self, data: dict) -> PaymentEvent:
        event = PaymentEvent(**data)
        self.db.add(event)
        self.db.flush()
        return event

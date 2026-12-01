from sqlalchemy.orm import Session
from app.repositories.registration_repo import RegistrationRepository
from app.models import Registration, RaceCategoryCode
from app.schemas import RegistrationCreate
from app.config import settings

# Notas: Evitar los duplicados de usaurios, no verifica si el usuario ya se registro.
# No verifica si se hizo un pago, tampoco integra los pagos todavía, y tampoco verifica si se acabaron los cupos
class RegistrationService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repo = RegistrationRepository(db)

    def create_registration(self, payload: RegistrationCreate) -> Registration:
        runner = self.repo.get_runner_by_document(payload.document_id)

        if runner is None:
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
                "emergency_contact_phone": payload.emergency_contact_phone
            }
        )

        if payload.category == RaceCategoryCode.FIVE_K:
            amount_to_cop = settings.PRICE_5K_COP
        elif payload.category == RaceCategoryCode.TEN_K:
            amount_to_cop = settings.PRICE_10k_COP
        else:
            raise Exception("Unsupported race category")

        registration = self.repo.create_registration(
            runner_id=runner.id,
            category=payload.category,
            amount_in_cop=amount_to_cop,
            tshirt_size=payload.tshirt_size
        )

        self.db.commit()
        self.db.refresh(registration)
        return registration
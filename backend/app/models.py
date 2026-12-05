import enum
from datetime import date, datetime

from sqlalchemy import Date, DateTime, Enum, ForeignKey, Integer, String, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class RaceCategoryCode(str, enum.Enum):
    FIVE_K = "FIVE_K"
    TEN_K = "TEN_K"


class RegistrationStatus(str, enum.Enum):
    PENDING = "pending"
    PAID = "paid"
    FAILED = "failed"


class Runner(Base):
    __tablename__ = "runners"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    firstname: Mapped[str] = mapped_column(String(120), nullable=False)
    lastname: Mapped[str] = mapped_column(String(120), nullable=False)
    document_id: Mapped[str] = mapped_column(
        String(100), unique=True, index=True, nullable=False
    )
    birthday: Mapped[date] = mapped_column(Date, nullable=False)
    phone_number: Mapped[str | None] = mapped_column(String(100), nullable=True)
    email: Mapped[str] = mapped_column(String(120), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    emergency_information: Mapped["EmergencyInformation | None"] = relationship(
        back_populates="runner",
        uselist=False,
    )
    registrations: Mapped[list["Registration"]] = relationship(back_populates="runner")


class EmergencyInformation(Base):
    __tablename__ = "emergency_information"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    runner_id: Mapped[int] = mapped_column(
        ForeignKey("runners.id"), unique=True, nullable=False
    )
    blood_type: Mapped[str] = mapped_column(String(5), nullable=False)
    eps: Mapped[str] = mapped_column(String(80), nullable=False)
    emergency_contact_name: Mapped[str | None] = mapped_column(
        String(120), nullable=True
    )
    emergency_contact_phone: Mapped[str | None] = mapped_column(
        String(30), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    runner: Mapped["Runner"] = relationship(back_populates="emergency_information")


class Registration(Base):
    __tablename__ = "registrations"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    runner_id: Mapped[int] = mapped_column(
        ForeignKey("runners.id"), nullable=False, index=True
    )
    tshirt_size: Mapped[str] = mapped_column(String(5), nullable=False)
    category: Mapped[RaceCategoryCode] = mapped_column(
        Enum(RaceCategoryCode), nullable=False, index=True
    )
    amount_in_cop: Mapped[int] = mapped_column(Integer, nullable=False)
    bib_number: Mapped[int | None] = mapped_column(Integer, unique=True, nullable=True)
    status: Mapped[RegistrationStatus] = mapped_column(
        Enum(RegistrationStatus),
        default=RegistrationStatus.PENDING,
        index=True,
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    runner: Mapped["Runner"] = relationship(back_populates="registrations")
    payments_events: Mapped[list["PaymentEvent"]] = relationship(
        back_populates="registration"
    )


class PaymentEvent(Base):
    __tablename__ = "payments_events"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    registration_id: Mapped[int] = mapped_column(
        ForeignKey("registrations.id"), nullable=False, index=True
    )
    gateway: Mapped[str | None] = mapped_column(String(40), nullable=True)
    external_transaction_id: Mapped[str | None] = mapped_column(
        String(120), unique=True, nullable=True
    )
    amount_in_cop: Mapped[int] = mapped_column(Integer, nullable=False)
    paid_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    received_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    registration: Mapped["Registration"] = relationship(
        back_populates="payments_events"
    )

import uuid

from sqlalchemy import String, Uuid, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base



class Store(Base):
    __tablename__ = "stores"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    name: Mapped[str] = mapped_column(String(150), nullable=False)
    code: Mapped[str] = mapped_column(
        String(30), unique=True, index=True, nullable=False
    )
    address: Mapped[str] = mapped_column(String(300), nullable=False)
    city: Mapped[str] = mapped_column(String(100), nullable=False)
    state: Mapped[str] = mapped_column(String(100), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


    orders: Mapped[list["Order"]] = relationship(
        "Order",
        back_populates="store",
    )

    incoming_transfers: Mapped[list["Transfer"]] = relationship(
        "Transfer",
        back_populates="destination_store",
    )

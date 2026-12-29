import uuid

from sqlalchemy import String, Uuid, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Warehouse(Base):
    __tablename__ = "warehouses"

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


    sensor_readings: Mapped[list["SensorReading"]] = relationship(
        "SensorReading",
        back_populates="warehouse",
    )

    inventory_batches: Mapped[list["InventoryBatch"]] = relationship(
        "InventoryBatch",
        back_populates="warehouse",
    )

    outgoing_transfers: Mapped[list["Transfer"]] = relationship(
        "Transfer",
        back_populates="source_warehouse",
        foreign_keys="Transfer.source_warehouse_id",
    )

    incoming_transfers: Mapped[list["Transfer"]] = relationship(
        "Transfer",
        back_populates="destination_warehouse",
        foreign_keys="Transfer.destination_warehouse_id",
    )
    incidents: Mapped[list["Incident"]] = relationship(
        "Incident",
        back_populates="warehouse",
    )

import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    Numeric,
    DateTime,
    ForeignKey,
    String,
    Uuid,
    CheckConstraint,
    Index,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base



class SensorReading(Base):
    __tablename__ = "sensor_readings"

    __table_args__ = (
        CheckConstraint(
            "humidity >= 0 AND humidity <= 100",
            name="ck_sensor_humidity_range",
        ),
        Index(
            "ix_sensor_warehouse_recorded",
            "warehouse_id",
            "recorded_at",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    warehouse_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("warehouses.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    sensor_code: Mapped[str] = mapped_column(
        String(60),
        nullable=False,
        index=True,
    )

    temperature: Mapped[Decimal] = mapped_column(
        Numeric(6, 2),
        nullable=False,
    )

    humidity: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
    )

    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    warehouse: Mapped["Warehouse"] = relationship(
    "Warehouse",
    back_populates="sensor_readings",
)
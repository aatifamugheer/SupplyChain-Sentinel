import uuid

from sqlalchemy import (
    String,
    Numeric,
    Date,
    DateTime,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint,
    Uuid,
    func,
)

from app.db.session import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship

from decimal import Decimal
class InventoryBatch(Base):
    __tablename__ = "inventory_batches"

    __table_args__ = (
        CheckConstraint(
            "quantity >= 0",
            name="ck_batch_quantity_nonnegative",
        ),
        CheckConstraint(
            "reserved_quantity >= 0",
            name="ck_batch_reserved_nonnegative",
        ),
        CheckConstraint(
            "reserved_quantity <= quantity",
            name="ck_batch_reserved_lte_quantity",
        ),
        UniqueConstraint(
            "warehouse_id",
            "batch_code",
            name="uq_warehouse_batch_code",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    batch_code: Mapped[str] = mapped_column(String(60), nullable=False)

    product_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("products.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    warehouse_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("warehouses.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    quantity: Mapped[Decimal] = mapped_column(
        Numeric(12, 3), nullable=False
    )

    reserved_quantity: Mapped[Decimal] = mapped_column(
        Numeric(12, 3), nullable=False, default=0
    )

    unit_cost: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )

    received_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    expiry_date: Mapped[Date] = mapped_column(Date, nullable=False)


    product: Mapped["Product"] = relationship(
        "Product",
        back_populates="batches",
    )

    warehouse: Mapped["Warehouse"] = relationship(
        "Warehouse",
        back_populates="inventory_batches",
    )

    quality_inspections: Mapped[list["QualityInspection"]] = relationship(
        "QualityInspection",
        back_populates="batch",
    )

    incidents: Mapped[list["Incident"]] = relationship(
        "Incident",
        back_populates="batch",
    )

    recommendations: Mapped[list["Recommendation"]] = relationship(
        "Recommendation",
        back_populates="batch",
    )

    transfers: Mapped[list["Transfer"]] = relationship(
        "Transfer",
        back_populates="batch",
    )

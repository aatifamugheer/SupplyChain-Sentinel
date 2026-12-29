
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    JSON,
    Numeric,
    String,
    Text,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base



class Recommendation(Base):
    __tablename__ = "recommendations"

    __table_args__ = (
        CheckConstraint(
            "priority_score >= 0 AND priority_score <= 1",
            name="ck_recommendation_priority_score",
        ),
        Index(
            "ix_recommendations_status_created",
            "status",
            "created_at",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    agent_run_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("agent_runs.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    batch_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("inventory_batches.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    recommendation_type: Mapped[str] = mapped_column(
        String(80),
        nullable=False,
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    rationale: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    proposed_action: Mapped[dict[str, Any]] = mapped_column(
        JSON,
        nullable=False,
    )

    evidence: Mapped[dict[str, Any] | None] = mapped_column(
        JSON,
        nullable=True,
    )

    priority_score: Mapped[float] = mapped_column(
        Numeric(5, 4),
        nullable=False,
        default=0.5,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="pending",
        index=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    expires_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    agent_run: Mapped["AgentRun | None"] = relationship(
    "AgentRun",
    back_populates="recommendations",
)

    batch: Mapped["InventoryBatch | None"] = relationship(
        "InventoryBatch",
        back_populates="recommendations",
    )

    approvals: Mapped[list["Approval"]] = relationship(
        "Approval",
        back_populates="recommendation",
    )

    transfers: Mapped[list["Transfer"]] = relationship(
        "Transfer",
        back_populates="recommendation",
    )
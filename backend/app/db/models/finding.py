import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Index,
    JSON,
    Numeric,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class InvestigationFinding(Base):
    __tablename__ = "investigation_findings"

    __table_args__ = (
        Index(
            "ix_investigation_findings_investigation",
            "investigation_id",
        ),
        Index(
            "ix_investigation_findings_category",
            "category",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )

    investigation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("investigations.id", ondelete="CASCADE"),
        nullable=False,
    )

    failure_signature_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("failure_signatures.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    # Finding information
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    category: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    severity: Mapped[str] = mapped_column(
        String(30),
        default="medium",
        nullable=False,
    )

    # AI confidence: 0.0 to 1.0
    confidence: Mapped[float | None] = mapped_column(
        Numeric(4, 3),
        nullable=True,
    )

    # Supporting evidence
    evidence: Mapped[list[dict[str, Any]]] = mapped_column(
        JSON,
        default=list,
        nullable=False,
    )

    # Suggested investigation actions
    suggested_steps: Mapped[list[str]] = mapped_column(
        JSON,
        default=list,
        nullable=False,
    )

    # Distinguish observed facts from hypotheses.
    finding_type: Mapped[str] = mapped_column(
        String(30),
        default="hypothesis",
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # Relationships
    investigation: Mapped["Investigation"] = relationship(
        back_populates="findings",
    )

    failure_signature: Mapped["FailureSignature | None"] = relationship(
        back_populates="findings",
    )

    def __repr__(self) -> str:
        return (
            f"<InvestigationFinding id={self.id} "
            f"title={self.title}>"
        )
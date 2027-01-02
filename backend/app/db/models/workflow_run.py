import uuid
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class WorkflowRun(Base):
    __tablename__ = "workflow_runs"

    __table_args__ = (
        UniqueConstraint(
            "repository_id",
            "github_run_id",
            name="uq_workflow_runs_repository_github_run",
        ),
        Index(
            "ix_workflow_runs_repository_created",
            "repository_id",
            "created_at",
        ),
        Index(
            "ix_workflow_runs_conclusion",
            "conclusion",
            "created_at",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )

    repository_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("repositories.id", ondelete="CASCADE"),
        nullable=False,
    )

    # GitHub workflow metadata
    github_run_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )

    github_workflow_id: Mapped[int | None] = mapped_column(
        BigInteger,
        nullable=True,
    )

    run_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    run_attempt: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False,
    )

    workflow_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    event: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    head_branch: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    head_sha: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
    )

    # Execution information
    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    conclusion: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    html_url: Mapped[str] = mapped_column(
        String(1024),
        nullable=False,
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    # Relationships
    repository: Mapped["Repository"] = relationship(
        back_populates="workflow_runs",
    )

    investigation: Mapped["Investigation | None"] = relationship(
        back_populates="workflow_run",
        cascade="all, delete-orphan",
        uselist=False,
        single_parent=True,
    )

    def __repr__(self) -> str:
        return (
            f"<WorkflowRun id={self.id} "
            f"github_run_id={self.github_run_id} "
            f"conclusion={self.conclusion}>"
        )
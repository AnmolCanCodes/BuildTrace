import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    BigInteger,
    DateTime,
    ForeignKey,
    Index,
    JSON,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class GitHubInstallation(Base):
    __tablename__ = "github_installations"

    __table_args__ = (
        Index(
            "ix_github_installations_account",
            "account_login",
            "account_type",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )

    # GitHub installation identifier
    installation_id: Mapped[int] = mapped_column(
        BigInteger,
        unique=True,
        nullable=False,
    )

    # User who connected the installation
    installed_by_user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # GitHub account information
    account_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )

    account_login: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    account_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    # GitHub installation configuration
    repository_selection: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    permissions: Mapped[dict[str, Any]] = mapped_column(
        JSON,
        default=dict,
        nullable=False,
    )

    # Installation lifecycle
    suspended_at: Mapped[datetime | None] = mapped_column(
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
    installed_by: Mapped["User"] = relationship(
        back_populates="github_installations",
    )

    repositories: Mapped[list["Repository"]] = relationship(
        back_populates="installation",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return (
            f"<GitHubInstallation "
            f"id={self.id} installation_id={self.installation_id}>"
        )
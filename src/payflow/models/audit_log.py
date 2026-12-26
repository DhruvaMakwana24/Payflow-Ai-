
from sqlalchemy import Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from payflow.core.database import Base


class AuditLog(Base):

    __tablename__ = "audit_logs"

    # Primary key
    audit_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Invoice associated with this action
    invoice_id: Mapped[int] = mapped_column(
        ForeignKey("invoices.invoice_id"),
        nullable=False
    )

    # Employee performing the action
    actor_user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.user_id"),
        nullable=True
    )

    # Action performed
    action: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Previous invoice status
    previous_status: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True
    )

    # New invoice status
    new_status: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True
    )

    # Additional action details
    details: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Action timestamp
    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.current_timestamp()
    )

    # Relationships
    invoice = relationship(
        "Invoice",
        back_populates="audit_logs"
    )

    actor = relationship(
        "User",
        back_populates="audit_logs"
    )

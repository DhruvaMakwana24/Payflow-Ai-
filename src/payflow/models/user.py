
from sqlalchemy import Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from payflow.core.database import Base


class User(Base):

    __tablename__ = "users"

    # Primary key
    user_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Employee name
    full_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    # Employee email
    email: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False
    )

    # Employee role
    role: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Account creation timestamp
    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.current_timestamp()
    )

    # Relationship with AuditLog
    audit_logs = relationship(
        "AuditLog",
        back_populates="actor"
    )

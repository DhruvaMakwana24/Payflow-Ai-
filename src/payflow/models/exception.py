
from sqlalchemy import Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from payflow.core.database import Base


class ExceptionRecord(Base):

    __tablename__ = "exceptions"

    # Primary key
    exception_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Link to invoice
    invoice_id: Mapped[int] = mapped_column(
        ForeignKey("invoices.invoice_id"),
        nullable=False
    )

    # Type of exception
    exception_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Severity: LOW, MEDIUM, HIGH, CRITICAL
    severity: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    # Explanation of the detected problem
    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Exception status
    status: Mapped[str] = mapped_column(
        String(30),
        default="OPEN",
        nullable=False
    )

    # When the exception was detected
    detected_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.current_timestamp()
    )

    # Relationship with Invoice
    invoice = relationship(
        "Invoice",
        back_populates="exceptions"
    )

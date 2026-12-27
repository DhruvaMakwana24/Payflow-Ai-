from sqlalchemy import Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from payflow.core.database import Base


class ExceptionRecord(Base):
    __tablename__ = "exceptions"

    exception_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    invoice_id: Mapped[int] = mapped_column(
        ForeignKey("invoices.invoice_id"), nullable=False
    )

    exception_type: Mapped[str] = mapped_column(String(100), nullable=False)
    severity: Mapped[str] = mapped_column(String(20), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)

    status: Mapped[str] = mapped_column(
        String(30), default="OPEN", nullable=False
    )

    detected_at: Mapped[DateTime] = mapped_column(
        DateTime, server_default=func.now()
    )

    invoice = relationship("Invoice", back_populates="exceptions")
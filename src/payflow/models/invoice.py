
from decimal import Decimal

from sqlalchemy import (
    Integer,
    String,
    Date,
    DateTime,
    ForeignKey,
    Numeric
)

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from payflow.core.database import Base


class Invoice(Base):

    __tablename__ = "invoices"

    # Primary key
    invoice_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Supplier invoice number
    invoice_number: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Link to supplier
    supplier_id: Mapped[int] = mapped_column(
        ForeignKey("suppliers.supplier_id"),
        nullable=False
    )

    # Link to purchase order (optional)
    po_id: Mapped[int | None] = mapped_column(
        ForeignKey("purchase_orders.po_id"),
        nullable=True
    )

    # Invoice date
    invoice_date: Mapped[Date] = mapped_column(
        Date,
        nullable=False
    )

    # Payment due date
    due_date: Mapped[Date | None] = mapped_column(
        Date,
        nullable=True
    )

    # Currency
    currency: Mapped[str] = mapped_column(
        String(3),
        default="EUR",
        nullable=False
    )

    # Invoice subtotal
    subtotal: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    # Tax amount
    tax_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    # Final invoice amount
    total_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    # Path to uploaded invoice document
    document_path: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    # Invoice processing status
    status: Mapped[str] = mapped_column(
        String(30),
        default="UPLOADED",
        nullable=False
    )

    # Creation timestamp
    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.current_timestamp()
    )

   # Relationship with Supplier
    supplier = relationship(
    "Supplier",
    back_populates="invoices"
    )

    # Relationship with PurchaseOrder
    purchase_order = relationship(
    "PurchaseOrder",
    back_populates="invoices"
    )

    # Relationship with InvoiceItem
    items = relationship(
    "InvoiceItem",
    back_populates="invoice"
    )

    # Relationship with ExceptionRecord
    exceptions = relationship(
    "ExceptionRecord",
    back_populates="invoice"
    )

    # Relationship with AuditLog
    audit_logs = relationship(
    "AuditLog",
    back_populates="invoice"
    )
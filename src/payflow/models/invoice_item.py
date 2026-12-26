
from decimal import Decimal

from sqlalchemy import Integer, String, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from payflow.core.database import Base


class InvoiceItem(Base):

    __tablename__ = "invoice_items"

    # Primary key
    invoice_item_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Link to invoice
    invoice_id: Mapped[int] = mapped_column(
        ForeignKey("invoices.invoice_id"),
        nullable=False
    )

    # Link to purchase order item (optional)
    po_item_id: Mapped[int | None] = mapped_column(
        ForeignKey("purchase_order_items.po_item_id"),
        nullable=True
    )

    # Product description from invoice
    item_description: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Quantity billed
    invoiced_quantity: Mapped[Decimal] = mapped_column(
        Numeric(12, 3),
        nullable=False
    )

    # Price per unit
    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    # Total for this invoice line
    line_total: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    # Relationships
    invoice = relationship(
        "Invoice",
        back_populates="items"
    )

    purchase_order_item = relationship(
        "PurchaseOrderItem",
        back_populates="invoice_items"
    )

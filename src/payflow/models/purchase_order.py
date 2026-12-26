
from sqlalchemy import (
    Integer,
    String,
    Date,
    DateTime,
    ForeignKey
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from payflow.core.database import Base


class PurchaseOrder(Base):

    __tablename__ = "purchase_orders"

    # Primary key
    po_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Purchase order number
    po_number: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    # Foreign key connecting purchase order to supplier
    supplier_id: Mapped[int] = mapped_column(
        ForeignKey("suppliers.supplier_id"),
        nullable=False
    )

    # Purchase order date
    order_date: Mapped[Date] = mapped_column(
        Date,
        nullable=False
    )

    # Currency, for example EUR
    currency: Mapped[str] = mapped_column(
        String(3),
        default="EUR",
        nullable=False
    )

    # Purchase order status
    status: Mapped[str] = mapped_column(
        String(30),
        default="DRAFT",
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
        back_populates="purchase_orders"
    )
    items = relationship(
        "PurchaseOrderItem",
        back_populates="purchase_order"
    )
    # Relationship with GoodsReceipt
    goods_receipts = relationship(
        "GoodsReceipt",
        back_populates="purchase_order"
    )
    # Relationship with Invoice
    invoices = relationship(
    "Invoice",
    back_populates="purchase_order"
   )
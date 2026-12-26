
from sqlalchemy import Integer, String, Date, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from payflow.core.database import Base


class GoodsReceipt(Base):

    __tablename__ = "goods_receipts"

    # Primary key
    gr_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Goods receipt number
    gr_number: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    # Link to purchase order
    po_id: Mapped[int] = mapped_column(
        ForeignKey("purchase_orders.po_id"),
        nullable=False
    )

    # Actual delivery date
    received_date: Mapped[Date] = mapped_column(
        Date,
        nullable=False
    )

    # Receipt status
    status: Mapped[str] = mapped_column(
        String(30),
        default="RECEIVED",
        nullable=False
    )

    # Record creation timestamp
    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.current_timestamp()
    )

    # Relationship with PurchaseOrder
    purchase_order = relationship(
        "PurchaseOrder",
        back_populates="goods_receipts"
    )

    # Relationship with GoodsReceiptItem
    items = relationship(
        "GoodsReceiptItem",
        back_populates="goods_receipt"
    )

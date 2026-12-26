
from decimal import Decimal

from sqlalchemy import Integer, String, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from payflow.core.database import Base


class GoodsReceiptItem(Base):

    __tablename__ = "goods_receipt_items"

    # Primary key
    gr_item_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Link to Goods Receipt
    gr_id: Mapped[int] = mapped_column(
        ForeignKey("goods_receipts.gr_id"),
        nullable=False
    )

    # Link to original Purchase Order Item
    po_item_id: Mapped[int] = mapped_column(
        ForeignKey("purchase_order_items.po_item_id"),
        nullable=False
    )

    # Quantity actually received
    received_quantity: Mapped[Decimal] = mapped_column(
        Numeric(12, 3),
        nullable=False
    )

    # Unit of measurement
    unit_of_measure: Mapped[str] = mapped_column(
        String(20),
        default="PCS",
        nullable=False
    )

    # Relationship with GoodsReceipt
    goods_receipt = relationship(
        "GoodsReceipt",
        back_populates="items"
    )
    # Relationship with PurchaseOrderItem
    purchase_order_item = relationship(
        "PurchaseOrderItem",
        back_populates="goods_receipt_items"
    )
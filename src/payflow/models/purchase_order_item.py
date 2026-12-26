
from decimal import Decimal
from sqlalchemy import Integer, String, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column,relationship
from payflow.core.database import Base


class PurchaseOrderItem(Base):

    __tablename__ = "purchase_order_items"

    # Primary key
    po_item_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Connect item to its purchase order
    po_id: Mapped[int] = mapped_column(
        ForeignKey("purchase_orders.po_id"),
        nullable=False
    )

    # Product description
    item_description: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Ordered quantity
    ordered_quantity: Mapped[Decimal] = mapped_column(
        Numeric(12, 3),
        nullable=False
    )

    # Price per unit
    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    # Unit of measurement
    unit_of_measure: Mapped[str] = mapped_column(
        String(20),
        default="PCS",
        nullable=False
    )
    # Relationship to the PurchaseOrder model
    purchase_order = relationship(
       "PurchaseOrder",
        back_populates="items"
    )
    # Relationship to the GoodsReceiptItem model
    goods_receipt_items = relationship( 
        "GoodsReceiptItem",
        back_populates="purchase_order_item"
    )
    # Relationship to the InvoiceItem model
    invoice_items = relationship(
    "InvoiceItem",
    back_populates="purchase_order_item"
    )
   
    # Relationship with InvoiceItem
    invoice_items = relationship(
    "InvoiceItem",
    back_populates="purchase_order_item"
   )
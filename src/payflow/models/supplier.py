
from sqlalchemy import String, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func


from payflow.core.database import Base


class Supplier(Base):

    __tablename__ = "suppliers"

    supplier_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    supplier_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    supplier_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    tax_id: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    email: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.current_timestamp()
    )
    # Relationship with PurchaseOrder
    purchase_orders = relationship(
        "PurchaseOrder",
        back_populates="supplier"
    )
    # Relationship with Invoice
    invoices = relationship(
        "Invoice",
        back_populates="supplier"
    )

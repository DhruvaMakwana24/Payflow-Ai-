
from datetime import date
from decimal import Decimal

from sqlalchemy import select

from payflow.core.database import SessionLocal
from payflow.models.purchase_order import PurchaseOrder
from payflow.models.purchase_order_item import PurchaseOrderItem
from payflow.models.goods_receipt import GoodsReceipt
from payflow.models.goods_receipt_item import GoodsReceiptItem

db = SessionLocal()

try:
    # Step 1: Find the purchase order using its PO number
    purchase_order = db.execute(
        select(PurchaseOrder).where(
            PurchaseOrder.po_number == "PO-2026-002"
        )
    ).scalar_one_or_none()

    if purchase_order is None:
        raise ValueError("Purchase order not found.")

    # Step 2: Find the item belonging to this purchase order
    po_item = db.execute(
        select(PurchaseOrderItem).where(
            PurchaseOrderItem.po_id == purchase_order.po_id
        )
    ).scalar_one_or_none()

    if po_item is None:
        raise ValueError("Purchase order item not found.")

    # Step 3: Prevent duplicate receipt creation
    existing_receipt = db.execute(
        select(GoodsReceipt).where(
            GoodsReceipt.gr_number == "GR-2026-004"
        )
    ).scalar_one_or_none()

    if existing_receipt:
        raise ValueError("This goods receipt already exists.")

    # Step 4: Create the receipt header
    new_receipt = GoodsReceipt(
        gr_number="GR-2026-004",
        po_id=purchase_order.po_id,
        received_date=date.today(),
        status="RECEIVED"
    )

    # Step 5: Record 110 received laptops
    received_item = GoodsReceiptItem(
        po_item_id=po_item.po_item_id,
        received_quantity=Decimal("110"),
        unit_of_measure="PCS"
    )

    new_receipt.items.append(received_item)

    # Step 6: Save
    db.add(new_receipt)
    db.commit()
    db.refresh(new_receipt)

    print("Over-delivery receipt created!")
    print("GR Number:", new_receipt.gr_number)
    print("PO Number:", purchase_order.po_number)
    print("Received Quantity:", received_item.received_quantity)

except Exception:
    db.rollback()
    raise

finally:
    db.close()


from datetime import date
from decimal import Decimal

from payflow.core.database import SessionLocal
from payflow.models.purchase_order import PurchaseOrder
from payflow.models.purchase_order_item import PurchaseOrderItem
from payflow.models.goods_receipt import GoodsReceipt
from payflow.models.goods_receipt_item import GoodsReceiptItem


db = SessionLocal()

try:
    # Step 1: Find the existing purchase order
    purchase_order = db.get(PurchaseOrder, 1)

    if purchase_order is None:
        raise ValueError("Purchase order not found.")

    # Step 2: Find the laptop item
    po_item = db.get(PurchaseOrderItem, 1)

    if po_item is None or po_item.po_id != purchase_order.po_id:
        raise ValueError("Purchase order item not found in this PO.")

    # Step 3: Create the goods receipt
    new_receipt = GoodsReceipt(
        gr_number="GR-2026-001",
        po_id=purchase_order.po_id,
        received_date=date.today(),
        status="RECEIVED"
    )

    new_receipt = GoodsReceipt(
            gr_number="GR-2026-002",
            po_id=purchase_order.po_id,
            received_date=date.today(),
            status="RECEIVED"
    )
    new_receipt = GoodsReceipt(
        gr_number="GR-2026-003",
        po_id=purchase_order.po_id,
        received_date=date.today(),
        status="RECEIVED"
    )
    # Step 4: Create the received item
    received_item = GoodsReceiptItem(
        po_item_id=po_item.po_item_id,
        received_quantity=Decimal("40"),
        unit_of_measure="PCS"
    )
    received_item = GoodsReceiptItem(
            po_item_id=po_item.po_item_id,
            received_quantity=Decimal("35"),
            unit_of_measure="PCS"
    )
    received_item = GoodsReceiptItem(
        po_item_id=po_item.po_item_id,
        received_quantity=Decimal("25"),
        unit_of_measure="PCS"
    )
    # Step 5: Connect the item to its receipt
    new_receipt.items.append(received_item)

    # Step 6: Save both records
    db.add(new_receipt)
    db.commit()
    db.refresh(new_receipt)

    print("Goods receipt created successfully!")
    print("GR ID:", new_receipt.gr_id)
    print("GR Number:", new_receipt.gr_number)
    print("PO ID:", new_receipt.po_id)
    print("Received quantity:", received_item.received_quantity)

except Exception:
    db.rollback()
    raise

finally:
    db.close()

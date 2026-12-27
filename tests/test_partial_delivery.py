
from decimal import Decimal
from datetime import date
from payflow.core.database import SessionLocal
from payflow.models.purchase_order import PurchaseOrder
from payflow.models.purchase_order_item import PurchaseOrderItem

db = SessionLocal()

try:
    # Step 1: Create a purchase order
    new_po = PurchaseOrder(
        po_number="PO-2026-003",
        supplier_id=1,
        order_date=date.today(),
        currency="EUR",
        status="ISSUED"
    )

    # Step 2: Add an item of 100 laptops
    new_item = PurchaseOrderItem(
        item_description="Business Laptop",
        ordered_quantity=Decimal("100"),
        unit_price=Decimal("800"),
        unit_of_measure="PCS"
    )

    new_po.items.append(new_item)

    # Step 3: Save purchase order and item
    db.add(new_po)
    db.commit()
    db.refresh(new_po)

    print("Purchase Order Created:", new_po.po_number)
    print("PO ID:", new_po.po_id)
    print("Ordered Quantity:", new_item.ordered_quantity)

except Exception:
    db.rollback()
    raise

finally:
    db.close()

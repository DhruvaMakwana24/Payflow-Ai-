
from datetime import date
from decimal import Decimal

from payflow.core.database import SessionLocal
from payflow.models.supplier import Supplier
from payflow.models.purchase_order import PurchaseOrder
from payflow.models.purchase_order_item import PurchaseOrderItem


db = SessionLocal()

try:
    # Step 1: Find our existing supplier
    supplier = db.get(Supplier, 1)

    if supplier is None:
        raise ValueError("Supplier with ID 1 does not exist.")

    # Step 2: Create a purchase order
    new_po = PurchaseOrder(
        po_number="PO-2026-001",
        supplier_id=supplier.supplier_id,
        order_date=date.today(),
        currency="EUR",
        status="ISSUED"
    )

    # Step 3: Create a purchase order item
    laptop = PurchaseOrderItem(
        item_description="Business Laptop",
        ordered_quantity=Decimal("100"),
        unit_price=Decimal("800.00"),
        unit_of_measure="PCS"
    )

    # Step 4: Connect the item to the purchase order
    new_po.items.append(laptop)

    # Step 5: Save both records
    db.add(new_po)
    db.commit()

    db.refresh(new_po)

    print("Purchase order created successfully!")
    print("PO ID:", new_po.po_id)
    print("PO Number:", new_po.po_number)
    print("Supplier:", supplier.supplier_name)
    print("Product:", laptop.item_description)
    print("Quantity:", laptop.ordered_quantity)
    print("Unit Price:", laptop.unit_price)

except Exception:
    db.rollback()
    raise

finally:
    db.close()

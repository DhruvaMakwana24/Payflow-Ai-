from datetime import date
from decimal import Decimal

from sqlalchemy import select

from payflow.core.database import SessionLocal
from payflow.models.invoice import Invoice
from payflow.models.invoice_item import InvoiceItem
from payflow.models.purchase_order import PurchaseOrder
from payflow.models.purchase_order_item import PurchaseOrderItem


db = SessionLocal()

try:
    # Step 1: Find the purchase order
    purchase_order = db.execute(
        select(PurchaseOrder).where(
            PurchaseOrder.po_number == "PO-2026-003"
        )
    ).scalar_one()

    # Step 2: Find the purchase order item
    po_item = db.execute(
        select(PurchaseOrderItem).where(
            PurchaseOrderItem.po_id == purchase_order.po_id
        )
    ).scalar_one()

    # Step 3: Check whether this test invoice already exists
    existing_invoice = db.execute(
        select(Invoice).where(
            Invoice.invoice_number == "INV-2026-001"
        )
    ).scalar_one_or_none()

    if existing_invoice:
        raise ValueError("Test invoice already exists.")

    # Step 4: Create invoice header
    invoice = Invoice(
        invoice_number="INV-2026-001",
        supplier_id=purchase_order.supplier_id,
        po_id=purchase_order.po_id,
        invoice_date=date(2026, 12, 26),
        currency="EUR",
        subtotal=Decimal("80000.00"),
        tax_amount=Decimal("15200.00"),
        total_amount=Decimal("95200.00")
    )

    # Step 5: Create invoice line item
    invoice_item = InvoiceItem(
        po_item_id=po_item.po_item_id,
        item_description=po_item.item_description,
        invoiced_quantity=Decimal("100.000"),
        unit_price=Decimal("800.00"),
        line_total=Decimal("80000.00")
    )

    # Step 6: Connect invoice and invoice item
    invoice.items.append(invoice_item)

    # Step 7: Save both records
    db.add(invoice)
    db.commit()

    db.refresh(invoice)

    print("Invoice created successfully!")
    print("Invoice ID:", invoice.invoice_id)
    print("Invoice Number:", invoice.invoice_number)
    print("PO Number:", purchase_order.po_number)
    print("Invoiced Quantity:", invoice_item.invoiced_quantity)
    print("Invoice Total:", invoice.total_amount)

except Exception:
    db.rollback()
    raise

finally:
    db.close()
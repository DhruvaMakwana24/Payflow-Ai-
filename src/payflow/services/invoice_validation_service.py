
from sqlalchemy import select

from payflow.core.database import SessionLocal
from payflow.models.invoice import Invoice
from payflow.services.goods_receipt_service import get_receipt_summary
from payflow.services.exception_service import create_exception


def validate_invoice(invoice_id: int):

    db = SessionLocal()

    try:
        # Step 1: Find the invoice
        invoice = db.execute(
            select(Invoice).where(
                Invoice.invoice_id == invoice_id
            )
        ).scalar_one_or_none()

        # Step 2: Check whether invoice exists
        if invoice is None:
            raise ValueError(
                f"Invoice {invoice_id} does not exist."
            )

        # Step 3: Retrieve invoice items
        invoice_items = invoice.items

        # Step 4: Prepare validation results
        validation_results = []

        # Step 5: Validate each invoice item
        for item in invoice_items:

            if item.po_item_id is None:
                continue

            receipt_summary = get_receipt_summary(item.po_item_id)

            received_quantity = receipt_summary["total_received"]
            invoiced_quantity = item.invoiced_quantity

            print("Item:", item.item_description)
            print("Invoiced:", invoiced_quantity)
            print("Received:", received_quantity)

            # Step 6: Compare invoiced and received quantities
            if invoiced_quantity > received_quantity:

                difference = invoiced_quantity - received_quantity

                description = (
                    f"Supplier invoiced {invoiced_quantity} units, "
                    f"but only {received_quantity} units were received. "
                    f"Difference: {difference} units."
                )

                validation_results.append({
                    "exception_type": "INVOICE_QUANTITY_EXCEEDS_RECEIVED",
                    "severity": "HIGH",
                    "po_item_id": item.po_item_id,
                    "item_description": item.item_description,
                    "invoiced_quantity": invoiced_quantity,
                    "received_quantity": received_quantity,
                    "difference": difference,
                    "description": description
                })

                # Step 7: Add exception to current session
                create_exception(
                    db=db,
                    invoice_id=invoice_id,
                    exception_type="INVOICE_QUANTITY_EXCEEDS_RECEIVED",
                    severity="HIGH",
                    description=description
                )

        # Step 8: Update invoice status
        if validation_results:
            invoice.status = "ON_HOLD"

        # Step 9: Commit once
        db.commit()

        return validation_results

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

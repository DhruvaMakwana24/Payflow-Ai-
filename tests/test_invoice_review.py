
from payflow.core.database import SessionLocal
from payflow.services.invoice_service import move_invoice_to_review

db = SessionLocal()

try:
    # Step 1: Move invoice to review
    invoice = move_invoice_to_review(
        db=db,
        invoice_id=1,
        user_id=1
    )

    # Step 2: Commit both changes
    db.commit()

    # Step 3: Refresh invoice from database
    db.refresh(invoice)

    print("Invoice moved to review successfully!")
    print("Invoice ID:", invoice.invoice_id)
    print("Invoice Number:", invoice.invoice_number)
    print("New Status:", invoice.status)

except Exception:
    db.rollback()
    raise

finally:
    db.close()

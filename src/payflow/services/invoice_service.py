
from sqlalchemy import select
from sqlalchemy.orm import Session

from payflow.models.invoice import Invoice
from payflow.models.exception import ExceptionRecord
from payflow.models.user import User
from payflow.models.audit_log import AuditLog
from payflow.services.invoice_validation_service import validate_invoice

def move_invoice_to_review(
    db: Session,
    invoice_id: int,
    user_id: int
):
    # Step 1: Find the invoice
    invoice = db.get(Invoice, invoice_id)

    if invoice is None:
        raise ValueError(
            f"Invoice {invoice_id} does not exist."
        )

    # Step 2: Find the employee
    user = db.get(User, user_id)

    if user is None:
        raise ValueError(
            f"User {user_id} does not exist."
        )

    # Step 3: Check employee role
    if user.role != "AP_REVIEWER":
        raise ValueError(
            "Only authorised AP reviewers can move invoices to review."
        )

    # Step 4: Check for unresolved exceptions
    unresolved_exception = db.execute(
        select(ExceptionRecord).where(
            ExceptionRecord.invoice_id == invoice_id,
            ExceptionRecord.status.in_(["OPEN", "UNDER_REVIEW"])
        )
    ).scalars().first()

    if unresolved_exception:
        raise ValueError(
            "Invoice has unresolved exceptions. "
            "Resolve or waive them before moving to review."
        )

    # Step 5: Check current invoice status
    if invoice.status != "ON_HOLD":
        raise ValueError(
            "Only ON_HOLD invoices can move to review."
        )
    # Step 6: Revalidate invoice
    validation_results = validate_invoice(
     db=db,
     invoice_id=invoice_id
   )

    if validation_results:
      raise ValueError(
        "Invoice validation failed. "
        "Resolve the new discrepancies before review."
     )
    # Step 7: Update invoice status
    previous_status = invoice.status
    invoice.status = "READY_FOR_REVIEW"

    # Step 8: Create an audit record
    audit_record = AuditLog(
        invoice_id=invoice_id,
        actor_user_id=user_id,
        action="INVOICE_READY_FOR_REVIEW",
        previous_status=previous_status,
        new_status="READY_FOR_REVIEW",
        details=(
            "Invoice is eligible for review because "
            "all existing blocking exceptions are resolved or waived."
        )
    )

    db.add(audit_record)

    return invoice

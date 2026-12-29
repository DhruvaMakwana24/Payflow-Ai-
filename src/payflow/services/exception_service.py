
from sqlalchemy import select, func
from sqlalchemy.orm import Session

from payflow.models.exception import ExceptionRecord
from payflow.models.user import User
from payflow.models.audit_log import AuditLog

def create_exception(
    db: Session,
    invoice_id: int,
    exception_type: str,
    severity: str,
    description: str
):
    # Step 1: Check whether an open exception already exists
    existing_exception = db.execute(
        select(ExceptionRecord).where(
            ExceptionRecord.invoice_id == invoice_id,
            ExceptionRecord.exception_type == exception_type,
            ExceptionRecord.status == "OPEN"
        )
    ).scalar_one_or_none()

    if existing_exception:
        return existing_exception

    # Step 2: Create a new exception
    new_exception = ExceptionRecord(
        invoice_id=invoice_id,
        exception_type=exception_type,
        severity=severity,
        description=description
    )

    # Step 3: Add it to the current session
    db.add(new_exception)

    return new_exception


def start_exception_review(
    db: Session,
    exception_id: int,
    user_id: int
):
    # Step 1: Find the exception
    exception = db.get(ExceptionRecord, exception_id)

    if exception is None:
        raise ValueError(
            f"Exception {exception_id} does not exist."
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
            "Only authorised AP reviewers can investigate exceptions."
        )

    # Step 4: Check exception status
    if exception.status != "OPEN":
        raise ValueError(
            "Only OPEN exceptions can enter review."
        )

    # Step 5: Update exception
    exception.status = "UNDER_REVIEW"
    exception.reviewed_by = user_id
    exception.reviewed_at = func.now()

    return exception
def resolve_exception(
    db: Session,
    exception_id: int,
    user_id: int,
    resolution_notes: str,
    evidence_reference: str
):
    # Step 1: Find the exception
    exception = db.get(ExceptionRecord, exception_id)

    if exception is None:
        raise ValueError(
            f"Exception {exception_id} does not exist."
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
            "Only authorised AP reviewers can resolve exceptions."
        )

    # Step 4: Check current exception status
    if exception.status != "UNDER_REVIEW":
        raise ValueError(
            "Only exceptions under review can be resolved."
        )

    # Step 5: Validate resolution information
    if not resolution_notes.strip():
        raise ValueError("Resolution notes are required.")

    if not evidence_reference.strip():
        raise ValueError("Evidence reference is required.")

    # Step 6: Update exception
    exception.status = "RESOLVED"
    exception.resolved_by = user_id
    exception.resolved_at = func.now()

    # Step 7: Create an audit record
    audit_record = AuditLog(
        invoice_id=exception.invoice_id,
        actor_user_id=user_id,
        action="EXCEPTION_RESOLVED",
        previous_status="UNDER_REVIEW",
        new_status="RESOLVED",
        details=(
            f"Resolution: {resolution_notes}. "
            f"Evidence: {evidence_reference}."
        )
    )

    db.add(audit_record)

    return exception
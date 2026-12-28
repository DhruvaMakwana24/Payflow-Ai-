from sqlalchemy import select
from sqlalchemy.orm import Session

from payflow.models.exception import ExceptionRecord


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
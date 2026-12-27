from payflow.core.database import SessionLocal
from payflow.models.exception import ExceptionRecord
from sqlalchemy import select

def create_exception(
    invoice_id: int,
    exception_type: str,
    severity: str,
    description: str
):
    db = SessionLocal()

    try:
        existing_exception = db.execute(
            select(ExceptionRecord).where(
                ExceptionRecord.invoice_id == invoice_id,
                ExceptionRecord.exception_type == exception_type,
                ExceptionRecord.status == "OPEN"
            )
        ).scalar_one_or_none()

        if existing_exception:
            return existing_exception

        new_exception = ExceptionRecord(
            invoice_id=invoice_id,
            exception_type=exception_type,
            severity=severity,
            description=description
        )

        db.add(new_exception)
        db.commit()
        db.refresh(new_exception)

        return new_exception

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
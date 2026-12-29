from payflow.core.database import SessionLocal
from payflow.services.exception_service import resolve_exception


db = SessionLocal()

try:
    exception = resolve_exception(
        db=db,
        exception_id=1,
        user_id=1,
        resolution_notes=(
            "The missing 40 laptops were delivered. "
            "The goods receipt was corrected and invoice "
            "validation passed."
        ),
        evidence_reference="GR-2026-006"
    )

    # Save exception update and audit log together
    db.commit()

    # Reload saved values
    db.refresh(exception)

    print("Exception resolved successfully!")
    print("Exception ID:", exception.exception_id)
    print("Status:", exception.status)
    print("Resolved by:", exception.resolved_by)
    print("Resolved at:", exception.resolved_at)

except Exception:
    db.rollback()
    raise

finally:
    db.close()
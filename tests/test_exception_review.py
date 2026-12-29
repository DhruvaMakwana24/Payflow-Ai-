from payflow.core.database import SessionLocal
from payflow.services.exception_service import start_exception_review


db = SessionLocal()

try:
    exception = start_exception_review(
        db=db,
        exception_id=1,
        user_id=1
    )

    db.commit()

    print("Exception review started successfully!")
    print("Exception ID:", exception.exception_id)
    print("Status:", exception.status)
    print("Reviewed by:", exception.reviewed_by)
    print("Reviewed at:", exception.reviewed_at)

except Exception:
    db.rollback()
    raise

finally:
    db.close()
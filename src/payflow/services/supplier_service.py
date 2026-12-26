
from sqlalchemy import select

from payflow.core.database import SessionLocal
from payflow.models.supplier import Supplier


def create_supplier(
    supplier_code,
    supplier_name,
    tax_id,
    email
):
    db = SessionLocal()

    try:
        # Check whether this supplier code already exists
        existing_supplier = db.execute(
            select(Supplier).where(
                Supplier.supplier_code == supplier_code
            )
        ).scalar_one_or_none()

        if existing_supplier:
            raise ValueError(
                f"Supplier code {supplier_code} already exists."
            )

        # Create a new supplier object
        new_supplier = Supplier(
            supplier_code=supplier_code,
            supplier_name=supplier_name,
            tax_id=tax_id,
            email=email
        )

        # Add supplier to the session
        db.add(new_supplier)

        # Save changes to MySQL
        db.commit()

        # Retrieve database-generated values
        db.refresh(new_supplier)

        return new_supplier

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

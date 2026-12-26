
from payflow.services.supplier_service import create_supplier

supplier = create_supplier(
    supplier_code="SUP001",
    supplier_name="ABC Technologies GmbH",
    tax_id="DE123456789",
    email="accounts@abc-technologies.example"
)

print("Supplier created successfully!")
print("Supplier ID:", supplier.supplier_id)
print("Supplier Name:", supplier.supplier_name)

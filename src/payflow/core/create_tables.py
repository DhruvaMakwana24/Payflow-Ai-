from payflow.core.database import engine, Base
from payflow.models import Supplier

# Create all registered tables
Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")
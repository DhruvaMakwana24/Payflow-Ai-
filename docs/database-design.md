
# PayFlow AI - Database Design

## 1. Database Overview

PayFlow AI will use MySQL as its relational database.

The database will store supplier information, purchase orders, goods receipts, invoices, invoice exceptions, users and audit records.

SQLAlchemy will be used to interact with the database from Python.

## 2. Database Tables

### 2.1 suppliers

Stores supplier information.

- supplier_id (Primary Key)
- supplier_code
- supplier_name
- tax_id
- email
- created_at

### 2.2 purchase_orders

Stores purchase order information.

- po_id (Primary Key)
- po_number
- supplier_id (Foreign Key)
- order_date
- currency
- status

### 2.3 purchase_order_items

Stores individual items within a purchase order.

- po_item_id (Primary Key)
- po_id (Foreign Key)
- item_description
- ordered_quantity
- unit_price
- unit_of_measure

### 2.4 goods_receipts

Stores goods receipt information.

- gr_id (Primary Key)
- gr_number
- po_id (Foreign Key)
- received_date
- status

### 2.5 goods_receipt_items

Stores individual received items.

- gr_item_id (Primary Key)
- gr_id (Foreign Key)
- po_item_id (Foreign Key)
- received_quantity
- unit_of_measure

### 2.6 invoices

Stores supplier invoice information.

- invoice_id (Primary Key)
- invoice_number
- supplier_id (Foreign Key)
- po_id (Foreign Key, nullable)
- invoice_date
- due_date
- currency
- subtotal
- tax_amount
- total_amount
- document_path
- status
- created_at

### 2.7 invoice_items

Stores individual items listed on an invoice.

- invoice_item_id (Primary Key)
- invoice_id (Foreign Key)
- po_item_id (Foreign Key, nullable)
- item_description
- invoiced_quantity
- unit_price
- line_total

### 2.8 exceptions

Stores discrepancies identified during invoice validation.

- exception_id (Primary Key)
- invoice_id (Foreign Key)
- exception_type
- severity
- description
- status
- detected_at

### 2.9 users

Stores application user information.

- user_id (Primary Key)
- full_name
- email
- role
- created_at

### 2.10 audit_logs

Stores important application activities.

- audit_id (Primary Key)
- invoice_id (Foreign Key)
- actor_user_id (Foreign Key, nullable)
- action
- details
- created_at

## 3. Entity Relationships

1. One supplier can have multiple purchase orders.
2. One supplier can have multiple invoices.
3. One purchase order can contain multiple purchase order items.
4. One purchase order can have multiple goods receipts.
5. One goods receipt can contain multiple goods receipt items.
6. One invoice can contain multiple invoice items.
7. One invoice can have multiple exceptions.
8. One user can perform multiple application activities.
9. One invoice can have multiple audit log entries.

## 4. Three-Way Matching

PayFlow AI will compare:

- Purchase Order: What was ordered?
- Goods Receipt: What was received?
- Supplier Invoice: What was invoiced?

The system will compare quantities and prices using deterministic Python business rules.

## 5. Important Database Decisions

1. Use primary keys to uniquely identify database records.
2. Use foreign keys to maintain relationships between tables.
3. Use DECIMAL for financial amounts instead of floating-point types.
4. Use appropriate timestamps to track record creation and activity.
5. Store document references in MySQL, not the actual invoice file contents.
6. Initially, assume one purchase order per invoice.
7. Support multiple partial goods receipts against one purchase order.
8. Detect duplicate invoices through application validation. Do not reject them at database insertion time, because the system needs to record and flag duplicate candidates.

## 6. Future Extensions

- Multiple purchase orders per invoice.
- Multiple currencies and exchange-rate handling.
- More detailed approval records.
- Supplier performance analytics.
- SAP integration.

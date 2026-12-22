# PayFlow AI - Database Design

## 1. Database Overview

PayFlow AI will use MySQL as its relational database.

The database will store and manage supplier information, purchase orders, goods receipts, invoices, invoice exceptions, users and audit records.

SQLAlchemy will be used as the Object Relational Mapper (ORM) to interact with the database from Python.

The database design will support invoice validation, three-way matching, exception management and human-reviewed invoice processing.

## 2. Database Tables

### 2.1 suppliers

Stores supplier information.

| Column | Description |
|---|---|
| supplier_id | Primary Key |
| supplier_code | Internal supplier reference |
| supplier_name | Supplier's business name |
| tax_id | Supplier tax identification number |
| email | Supplier contact email |
| created_at | Record creation timestamp |

### 2.2 purchase_orders

Stores purchase order header information.

| Column | Description |
|---|---|
| po_id | Primary Key |
| po_number | Unique purchase order reference |
| supplier_id | Foreign Key referencing suppliers |
| order_date | Date the purchase order was created |
| currency | Purchase order currency |
| status | Current purchase order status |

### 2.3 purchase_order_items

Stores individual products or services within a purchase order.

| Column | Description |
|---|---|
| po_item_id | Primary Key |
| po_id | Foreign Key referencing purchase_orders |
| item_description | Product or service description |
| ordered_quantity | Quantity ordered |
| unit_price | Agreed price per unit |
| unit_of_measure | Unit such as pieces, kilograms or hours |

### 2.4 goods_receipts

Stores individual goods receipt records.

Each delivery will have a separate goods receipt, even when multiple deliveries belong to the same purchase order.

| Column | Description |
|---|---|
| gr_id | Primary Key |
| gr_number | Unique goods receipt reference |
| po_id | Foreign Key referencing purchase_orders |
| received_date | Date goods were received |
| status | Goods receipt status |

### 2.5 goods_receipt_items

Stores individual products received in each delivery.

| Column | Description |
|---|---|
| gr_item_id | Primary Key |
| gr_id | Foreign Key referencing goods_receipts |
| po_item_id | Foreign Key referencing purchase_order_items |
| received_quantity | Quantity received |
| unit_of_measure | Unit of measurement |

One purchase order item can have multiple goods receipt item records across partial deliveries.

### 2.6 invoices

Stores supplier invoice header information.

| Column | Description |
|---|---|
| invoice_id | Primary Key |
| invoice_number | Supplier invoice reference |
| supplier_id | Foreign Key referencing suppliers |
| po_id | Foreign Key referencing purchase_orders (nullable) |
| invoice_date | Invoice issue date |
| due_date | Payment due date |
| currency | Invoice currency |
| subtotal | Invoice subtotal |
| tax_amount | Total tax amount |
| total_amount | Final invoice amount |
| document_path | Location of the original invoice document |
| status | Current invoice processing status |
| created_at | Record creation timestamp |

Initially, one invoice will reference one purchase order. Support for invoices containing multiple purchase orders can be added later.

### 2.7 invoice_items

Stores individual products or services listed on an invoice.

| Column | Description |
|---|---|
| invoice_item_id | Primary Key |
| invoice_id | Foreign Key referencing invoices |
| po_item_id | Foreign Key referencing purchase_order_items (nullable) |
| item_description | Invoiced product or service description |
| invoiced_quantity | Quantity billed by the supplier |
| unit_price | Price per unit on the invoice |
| line_total | Total amount for the invoice line |

One invoice can contain multiple invoice items.

Each invoice item can be linked to its corresponding purchase order item for validation.

### 2.8 exceptions

Stores discrepancies and validation issues identified during invoice processing.

| Column | Description |
|---|---|
| exception_id | Primary Key |
| invoice_id | Foreign Key referencing invoices |
| exception_type | Type of detected discrepancy |
| severity | Exception severity |
| description | Explanation of the detected issue |
| status | Current exception resolution status |
| detected_at | Timestamp when the exception was identified |

An invoice can have multiple exceptions, and each exception will be tracked independently.

Examples of exceptions:

- Quantity mismatch
- Price mismatch
- Duplicate invoice
- Missing goods receipt
- Over-delivery
- Missing purchase order reference

### 2.9 users

Stores application user information.

| Column | Description |
|---|---|
| user_id | Primary Key |
| full_name | User's full name |
| email | User's email address |
| role | Application role |
| created_at | Record creation timestamp |

Application roles:

- Accounts Payable Specialist
- Finance Manager
- Procurement Officer
- System Administrator

### 2.10 audit_logs

Stores important application activities and maintains a traceable history of changes.

| Column | Description |
|---|---|
| audit_id | Primary Key |
| invoice_id | Foreign Key referencing invoices |
| actor_user_id | Foreign Key referencing users (nullable for system actions) |
| action | Action performed |
| previous_status | Previous invoice status (nullable) |
| new_status | New invoice status (nullable) |
| details | Additional information about the action |
| created_at | Timestamp of the activity |

Audit records will be append-only during normal application operations.

Examples of recorded activities:

- Invoice uploaded
- Invoice validation completed
- Exception detected
- Invoice placed on hold
- Exception resolved
- Invoice approved or rejected
- Invoice status changed

## 3. Entity Relationships

The database will use primary keys and foreign keys to maintain relationships between entities.

1. One supplier can have multiple purchase orders.
2. One supplier can have multiple invoices.
3. One purchase order can contain multiple purchase order items.
4. One purchase order can have multiple goods receipts.
5. One goods receipt can contain multiple goods receipt items.
6. One purchase order item can have multiple goods receipt item records across partial deliveries.
7. One invoice can contain multiple invoice items.
8. One invoice can have multiple exceptions.
9. One user can perform multiple application activities.
10. One invoice can have multiple audit log entries.

## 4. Three-Way Matching

PayFlow AI will use deterministic business rules to compare purchase orders, goods receipts and supplier invoices.

The objective is to verify whether the invoiced products, quantities and prices are consistent with the procurement records.

### 4.1 Purchase Order vs Goods Receipt

Purpose: Verify how much was ordered compared with how much was received.

Example:

- Ordered quantity: 100 laptops
- First delivery: 60 laptops
- Second delivery: 40 laptops
- Total received: 100 laptops

The system will aggregate received quantities across all relevant goods receipt records and compare them with the ordered quantity.

Possible outcomes:

- Received quantity equals ordered quantity: Fully received.
- Received quantity is less than ordered quantity: Partial delivery.
- Received quantity exceeds ordered quantity: Over-delivery exception.

### 4.2 Purchase Order vs Invoice

Purpose: Verify whether the invoiced products, quantities and prices correspond to the purchase order.

The system will check:

- Product or service reference
- Invoiced quantity
- Agreed unit price
- Line total
- Currency

### 4.3 Goods Receipt vs Invoice

Purpose: Verify whether the supplier is invoicing quantities that have actually been received, according to the applicable invoicing policy.

Example:

- Ordered quantity: 60 laptops
- Received quantity: 50 laptops
- Invoiced quantity: 60 laptops

PayFlow AI will identify a quantity mismatch of 10 laptops and create an exception.

The invoice will be placed on hold when the mismatch is a blocking issue.

### 4.4 Partial Delivery Handling

PayFlow AI will support multiple deliveries against one purchase order.

Each delivery will be stored as a separate goods receipt.

The system will not automatically treat every partial delivery as an invoice error. It will consider the invoiced quantity, received quantity and applicable supplier agreement or invoicing policy.

For example, if 60 out of 100 laptops have been delivered and the supplier invoices only those 60 laptops, the invoice may continue through validation if partial invoicing is permitted.

### 4.5 Business Validation Principle

All financial calculations and matching decisions will be performed using deterministic Python business rules.

AI will assist with exception investigation, policy retrieval and explanations, but it will not independently approve payments or modify financial records.

## 5. Invoice and Exception Status Management

### 5.1 Invoice Statuses

| Status | Description |
|---|---|
| UPLOADED | Invoice document received |
| PROCESSING | Invoice is being extracted and validated |
| ON_HOLD | Blocking exception requires investigation |
| READY_FOR_REVIEW | Automated checks completed; awaiting human review |
| APPROVED | Authorised employee approved the invoice |
| REJECTED | Authorised employee rejected the invoice |

### 5.2 Exception Statuses

| Status | Description |
|---|---|
| OPEN | Exception detected and awaiting investigation |
| UNDER_REVIEW | Employee is investigating the exception |
| RESOLVED | Exception has been resolved |
| WAIVED | Exception has been explicitly accepted by an authorised employee |

An invoice with multiple exceptions will remain on hold while any blocking exception remains unresolved.

Resolving one exception will not automatically resolve the other exceptions.

Non-blocking warnings may remain recorded without preventing the invoice from progressing.

## 6. Important Database Decisions

1. Use primary keys to uniquely identify database records.
2. Use foreign keys to maintain relationships between tables.
3. Use DECIMAL for financial values instead of floating-point data types.
4. Use appropriate timestamps to track record creation and important activities.
5. Store document references in MySQL rather than storing the actual invoice file contents in database columns.
6. Initially, support one purchase order per invoice.
7. Support multiple partial goods receipts against one purchase order.
8. Store each delivery as a separate goods receipt.
9. Track individual invoice exceptions independently.
10. Detect potential duplicate invoices through application-level validation rather than silently discarding them.
11. Record important user and system actions in audit_logs.
12. Keep audit history append-only during normal application operations.
13. Require authorised human review for invoice approval and exception waivers.
14. Perform quantity matching and financial calculations through deterministic business logic.

### 6.1 Duplicate Invoice Detection

The application will identify potential duplicate invoices using a combination of:

- Supplier ID
- Invoice number
- Invoice date
- Total invoice amount

Potential duplicates will be flagged for investigation.

The system will preserve the submitted invoice record and its validation history rather than silently discarding it.

## 7. Future Extensions

The following capabilities may be introduced in later versions:

- Multiple purchase orders per invoice through an invoice_purchase_orders junction table.
- Multiple partial invoices against the same purchase order, with cumulative invoiced quantity tracking.
- Detailed approval and recommendation records.
- Multi-currency exchange-rate handling.
- Supplier performance analytics.
- SAP integration.
- Cloud document storage such as Amazon S3.docker ps
- More advanced role-based access control.

## 8. Database Design Summary

The initial database consists of 10 core tables:

1. suppliers
2. purchase_orders
3. purchase_order_items
4. goods_receipts
5. goods_receipt_items
6. invoices
7. invoice_items
8. exceptions
9. users
10. audit_logs

This database structure provides the foundation for invoice processing, procurement validation, three-way matching, exception investigation and auditable human decision-making in PayFlow AI.
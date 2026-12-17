
# PayFlow AI - Software Requirements

## 1. Functional Requirements

Functional requirements describe what the system must do.

| ID | Requirement | Description |
|---|---|---|
| FR-01 | Invoice Upload | Users can upload supplier invoices in PDF or image format. |
| FR-02 | Data Extraction | Extract supplier name, invoice number, date, total amount and line items. |
| FR-03 | Data Validation | Validate required fields, formats and invoice totals. |
| FR-04 | Duplicate Detection | Identify potentially duplicated invoices. |
| FR-05 | Purchase Order Matching | Compare invoice details against purchase orders. |
| FR-06 | Goods Receipt Matching | Compare invoiced quantities against received quantities. |
| FR-07 | Exception Detection | Identify discrepancies and missing information. |
| FR-08 | Policy Retrieval | Retrieve relevant procurement policies using RAG. |
| FR-09 | AI Investigation | Generate explanations for detected exceptions. |
| FR-10 | Recommendations | Suggest corrective actions supported by evidence. |
| FR-11 | Human Approval | Allow authorised employees to approve or reject recommendations. |
| FR-12 | Audit History | Record important processing and approval activities. |
| FR-13 | Monitoring | Track processing failures and application activity. |

## 2. Non-Functional Requirements

Non-functional requirements describe how the system should operate.

| ID | Requirement | Description |
|---|---|---|
| NFR-01 | Security | Protect documents, credentials and user information. |
| NFR-02 | Reliability | Handle processing failures and support retries. |
| NFR-03 | Accuracy | Use deterministic calculations for financial validation. |
| NFR-04 | Traceability | Maintain evidence for extracted data and decisions. |
| NFR-05 | Maintainability | Keep application modules separate and organised. |
| NFR-06 | Scalability | Allow independent scaling of background workers. |
| NFR-07 | Performance | Measure API response and invoice processing times. |
| NFR-08 | Testability | Include automated unit and integration tests. |
| NFR-09 | Observability | Provide logs, metrics and distributed tracing. |
| NFR-10 | Human Oversight | AI must never independently authorise payments. |

## 3. User Roles

### 3.1 Accounts Payable Specialist
- Upload invoices.
- Review extracted invoice information.
- View detected exceptions.
- Add investigation notes.

### 3.2 Finance Manager
- Review exception explanations.
- Review recommendations and supporting evidence.
- Approve or reject recommendations.
- View audit history.

### 3.3 Procurement Officer
- Review purchase order discrepancies.
- Verify goods receipt information.
- Add procurement investigation notes.

### 3.4 System Administrator
- Manage users and access permissions.
- Configure application settings.
- Monitor technical activity and processing failures.

## 4. Important Business Rule

AI can investigate and recommend, but only an authorised human can approve a recommendation.

Actual supplier payment execution is outside the initial project scope.

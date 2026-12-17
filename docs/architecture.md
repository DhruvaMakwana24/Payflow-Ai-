
# PayFlow AI - System Architecture

## 1. Architecture Overview

PayFlow AI will use a modular, service-oriented architecture.

The application will separate invoice processing, business validation, AI investigation, database access and background processing.

The initial version will expose functionality through a FastAPI backend.

## 2. Main System Components

### 2.1 API Layer
Technology: Python and FastAPI

Responsibilities:
- Accept invoice uploads.
- Expose invoice-related API endpoints.
- Receive user requests.
- Return invoice processing results.
- Manage access to application services.

  ### Document Storage

      Initial implementation: Local file storage.

      Future implementation: Amazon S3.

      Responsibilities:
     - Store uploaded invoice documents.
     - Maintain document references.
     - Protect stored invoice files.

### 2.2 Invoice Processing Layer
Technology: Python

Responsibilities:
- Read invoice documents.
- Extract invoice information.
- Validate extracted fields.
- Detect duplicate invoices.
- Compare invoices against purchase orders and goods receipts.
- Identify exceptions.

### 2.3 Database Layer
Technology: MySQL and SQLAlchemy

Responsibilities:
- Store supplier information.
- Store invoice records.
- Store purchase orders.
- Store goods receipts.
- Store processing results and audit records.

### 2.4 AI Investigation Layer
Technology: LLM, RAG and LangGraph

Responsibilities:
- Retrieve relevant procurement policies.
- Investigate detected invoice exceptions.
- Explain discrepancies.
- Recommend possible corrective actions.
- Provide supporting evidence.

### 2.5 Background Processing Layer
Technology: Amazon SQS, LocalStack and Python workers

Responsibilities:
- Process invoice jobs asynchronously.
- Handle processing failures.
- Retry eligible failed jobs.
- Send repeatedly failed jobs to a Dead Letter Queue (DLQ).

LocalStack will simulate AWS services during local development.

### 2.6 Monitoring Layer
Technology: Prometheus, Grafana and OpenTelemetry

Responsibilities:
- Monitor API activity.
- Track processing failures.
- Collect application metrics.
- Support troubleshooting and performance analysis.

## 3. High-Level Processing Flow

1. An Accounts Payable Specialist uploads an invoice through the API.
2. The API stores the document and creates an invoice record.
3. An invoice processing job is added to the message queue.
4. A background worker processes the invoice.
5. Python extracts and validates invoice information.
6. Business rules compare the invoice against the PO and GR.
7. Detected exceptions are sent to the AI investigation workflow.
8. The AI retrieves relevant policies and generates an explanation.
9. The system stores the results and recommendation.
10. A Finance Manager reviews the evidence and makes the approval decision.
11. The system records the decision in the audit history.

## 4. Architecture Diagram


```mermaid
flowchart TD
    A[Accounts Payable Specialist] --> B[FastAPI Backend]
    B --> C[Document Storage]
    B --> D[MySQL Database]
    B --> E[Amazon SQS]

    E --> F[Background Worker]
    F --> G[Invoice Extraction]
    G --> H[Python Validation Rules]
    H --> I[Three-Way Matching]

    I --> J{Exception Found?}
    J -->|Yes| K[AI Investigation - LangGraph]
    J -->|No| M[Validated Invoice]

    K --> L[RAG Policy Retrieval]
    L --> N[Recommendation and Evidence]
    N --> O[Finance Manager Review]
    O --> P[Human Approval Decision]
    P --> D

    Q[Monitoring] -.-> B
    Q -.-> F
    Q -.-> K
```

## 5. Technology Stack

| Layer | Technology |
|---|---|
| Programming Language | Python |
| Backend API | FastAPI |
| Database | MySQL |
| ORM | SQLAlchemy |
| AI Workflow | LangGraph |
| Retrieval | RAG |
| Message Queue | Amazon SQS |
| Local AWS Simulation | LocalStack |
| Cache | Redis (optional) |
| Containerisation | Docker |
| Orchestration | Kubernetes |
| Deployment Packaging | Helm |
| Infrastructure | Terraform |
| CI/CD | Jenkins |
| GitOps | Argo CD |
| Monitoring | Prometheus and Grafana |
| Distributed Tracing | OpenTelemetry and Jaeger |
| Testing | pytest |

## 6. Important Architecture Decisions

1. Financial calculations and validation will use deterministic Python business rules.
2. AI will assist with investigation and recommendations, not financial authorisation.
3. MySQL will store persistent business records.
4. Background workers will handle invoice processing independently of API requests.
5. The initial version will run locally before cloud deployment.
6. Real supplier payments and direct live SAP integration are outside the initial scope.

## 7. Future Extensions

- Integration with SAP systems.
- Cloud deployment using AWS.
- Scalable worker infrastructure.
- Advanced invoice analytics.
- More sophisticated AI investigation workflows.

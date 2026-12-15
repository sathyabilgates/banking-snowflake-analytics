# Technical Architecture

## Data Flow

```mermaid
flowchart TD
    A[Python Synthetic Data] --> B[CSV Files]
    B --> C[Internal Stage]
    C --> D[COPY INTO]
    D --> E[RAW Schema]
    E --> F[Data Quality]
    F --> G[AUDIT Schema]
    E --> H[Snowflake Stream]
    H --> I[Snowflake Task]
    I --> J[CDC Procedure]
    J --> K[MERGE]
    K --> L[PROCESSED Schema]
    J --> G
    E --> M[CURATED Dynamic Tables]
    L --> M
    M --> N[REPORTING Views]
    L --> N
    L --> O[Clone and Recovery Demo]
```

## Layer Responsibilities

| Layer | Responsibility |
|---|---|
| Source | Synthetic banking data generation |
| Ingestion | Internal stage and COPY INTO |
| RAW | Source-aligned data storage |
| PROCESSED | CDC-synchronized transactions |
| CURATED | Dynamic Table transformations |
| REPORTING | Business-facing analytics |
| AUDIT | Quality checks and execution logs |

## Design Decisions

- Dedicated database and warehouse.
- Explicit COPY column mapping.
- Standard Stream for change data capture.
- MERGE based on immutable transaction IDs.
- Transactional CDC processing and audit logging.
- Dynamic Tables for managed analytics.
- Reporting views for business consumption.
- Isolated clone for recovery demonstrations.

## Deployment Dependencies

1. Create database, warehouse and schemas.
2. Create source tables.
3. Create file format and internal stage.
4. Generate and upload CSV files.
5. Perform initial data loading.
6. Create audit objects and validate source data.
7. Initialize processed transaction snapshot.
8. Create stream, CDC procedure and task.
9. Create Dynamic Tables.
10. Create reporting views.

Audit tables must exist before CDC procedure execution.
Snapshot and stream initialization require a controlled
boundary to prevent missing concurrent changes.

## Limitations

Synthetic educational project.
Fresh deployment and concurrent processing require
additional validation.

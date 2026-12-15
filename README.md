# Banking Transaction Analytics Platform

An end-to-end Snowflake-native data engineering project
for banking transaction processing, change data capture,
data quality, automated incremental processing and
business analytics using synthetic banking data.

![Snowflake](https://img.shields.io/badge/Snowflake-29B5E8?style=for-the-badge&logo=snowflake&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791?style=for-the-badge)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github)

## Project Overview

This project demonstrates the implementation of a
Snowflake-native banking analytics platform covering
the complete data engineering lifecycle, from synthetic
data generation to business-ready reporting.

The platform processes customer, branch, account and
transaction data using Snowflake internal stages,
COPY INTO, Streams, Tasks, MERGE operations, stored
procedures, Dynamic Tables and reporting views.

## Project Objectives

- Generate realistic synthetic banking datasets.
- Implement batch ingestion using Snowflake COPY INTO.
- Validate data quality and referential integrity.
- Implement native Change Data Capture using Streams.
- Automate incremental processing using Tasks.
- Implement INSERT, UPDATE and DELETE propagation.
- Maintain execution logs and reconciliation results.
- Build curated analytics using Dynamic Tables.
- Demonstrate Time Travel, cloning and recovery concepts.
- Manage warehouse compute consumption.

## System Architecture

```mermaid
flowchart TD
    A[Python and Faker] --> B[Four CSV Datasets]
    B --> C[Snowflake Internal Stage]
    C --> D[COPY INTO]
    D --> E[RAW Schema]

    E --> F[Data Quality Validation]
    F --> G[AUDIT Schema]

    E --> H[Transaction Stream]
    H --> I[Scheduled Snowflake Task]
    I --> J[CDC Stored Procedure]
    J --> K[MERGE Operation]
    K --> L[PROCESSED Schema]
    J --> G

    E --> M[CURATED Dynamic Tables]
    L --> M
    L --> N[REPORTING Views]
    M --> N

    N --> O[Business Analytics]
    L --> P[Clone and Time Travel Demo]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Synthetic data generation |
| Faker | Synthetic customer information |
| Pandas | Source data validation |
| Snowflake | Cloud data warehouse |
| SQL | Transformation and analytics |
| Internal Stage | CSV file storage |
| COPY INTO | Batch ingestion |
| Streams | Native change data capture |
| Tasks | Scheduled CDC processing |
| Stored Procedures | Processing and audit automation |
| MERGE | Incremental data synchronization |
| Dynamic Tables | Curated analytics |
| Time Travel | Historical data access |
| Zero Copy Cloning | Isolated testing |
| Git and GitHub | Version control |
| Ubuntu / WSL | Development environment |

## Dataset Statistics

| Dataset | Initial Records |
|---|---:|
| Customers | 500 |
| Branches | 20 |
| Accounts | 750 |
| Transactions | 10,000 |
| Total | 11,270 |

All datasets are synthetically generated for educational
and portfolio purposes. No real banking customer data
is used.

## Entity Relationship Diagram

```mermaid
erDiagram
    CUSTOMERS ||--o{ ACCOUNTS : owns
    BRANCHES ||--o{ ACCOUNTS : manages
    ACCOUNTS ||--o{ TRANSACTIONS : generates

    CUSTOMERS {
        number CUSTOMER_ID PK
        varchar CUSTOMER_NAME
        varchar EMAIL
        varchar CITY
        varchar CUSTOMER_STATUS
    }

    BRANCHES {
        number BRANCH_ID PK
        varchar BRANCH_NAME
        varchar IFSC_CODE UK
        varchar CITY
    }

    ACCOUNTS {
        number ACCOUNT_ID PK
        number CUSTOMER_ID FK
        number BRANCH_ID FK
        varchar ACCOUNT_NUMBER UK
        varchar ACCOUNT_TYPE
        decimal OPENING_BALANCE
    }

    TRANSACTIONS {
        number TRANSACTION_ID PK
        number ACCOUNT_ID FK
        varchar TRANSACTION_TYPE
        decimal TRANSACTION_AMOUNT
        timestamp TRANSACTION_DATE
        varchar TRANSACTION_STATUS
        varchar REFERENCE_NUMBER
    }
```

## Snowflake Database Architecture

Database: BANKING_DB

Warehouse: BANKING_WH

Warehouse Size: X-Small

Auto Suspend: 60 seconds

Auto Resume: Enabled

| Schema | Responsibility |
|---|---|
| RAW | Source tables and ingestion objects |
| PROCESSED | CDC-synchronized transactions |
| CURATED | Business transformation and analytics |
| REPORTING | Business-facing SQL views |
| AUDIT | Validation, reconciliation and execution logs |

## Implemented Snowflake Objects

| Object | Count |
|---|---:|
| Project schemas | 5 |
| Regular tables | 10 |
| Dynamic Tables | 4 |
| Views | 8 |
| Streams | 1 |
| Tasks | 1 |
| Stored Procedures | 2 |
| Internal Stages | 1 |
| File Formats | 1 |

Regular tables include audit and demonstration tables.

## Batch Ingestion

The Python-generated CSV files are uploaded to a named
Snowflake internal stage.

A reusable CSV file format handles delimiters, headers,
null values, date formats and timestamp formats.

COPY INTO loads source files into the RAW schema.

Initial transaction ingestion results:

| Metric | Result |
|---|---:|
| Source transactions | 10,000 |
| Loaded transactions | 10,000 |
| Loading errors | 0 |
| Source transaction amount | INR 516,443,476.18 |
| Target transaction amount | INR 516,443,476.18 |
| Amount difference | 0.00 |
| Reconciliation | PASS |

## Change Data Capture

A standard Snowflake Stream tracks INSERT, UPDATE
and DELETE operations on the RAW transaction table.

The CDC processing procedure uses MERGE to synchronize
changes into the PROCESSED transaction table.

```mermaid
flowchart LR
    A[RAW Transactions] --> B[Standard Stream]
    B --> C[Snowflake Task]
    C --> D[CDC Procedure]
    D --> E{MERGE}
    E --> F[Insert]
    E --> G[Update]
    E --> H[Delete]
    F --> I[PROCESSED Transactions]
    G --> I
    H --> I
    D --> J[Execution Audit Log]
```

### CDC Features

- Standard delta stream.
- Stream metadata-based change identification.
- Update handling using INSERT and DELETE metadata.
- Conditional MERGE processing.
- Transactional processing and audit logging.
- Scheduled task with a one-minute interval.
- SYSTEM$STREAM_HAS_DATA condition.
- Task suspension after repeated failures.
- Manual and automated CDC demonstrations.

An automated CDC test successfully propagated a new
transaction into the PROCESSED schema.

Manual CDC reconciliation returned zero differences
in both RAW-to-PROCESSED and PROCESSED-to-RAW checks.

## Data Quality Framework

The project implements 15 SQL-based validation rules.

| Category | Validation |
|---|---|
| Primary keys | Duplicate customer, branch, account and transaction IDs |
| Referential integrity | Account-to-customer, account-to-branch and transaction-to-account |
| Transaction amount | Positive and non-null values |
| Transaction type | Accepted transaction categories |
| Transaction status | Accepted status values |
| Reference number | Uniqueness and null checks |
| Account number | Uniqueness and null checks |
| Transaction mode | Accepted payment modes |
| Business dates | Transaction date after account opening |
| Mandatory fields | Required transaction attributes |

### Data Quality Results

- Total checks: 15
- Passed checks: 15
- Failed checks: 0
- Initial matched transactions: 10,000
- Initial missing transactions: 0
- Initial extra transactions: 0
- Initial modified transactions: 0
- Initial reconciliation status: PASS

These results represent the recorded validation runs,
not a guarantee that all future data will pass.

## Curated Analytics Layer

| Dynamic Table | Records | Observed Refresh Mode |
|---|---:|---|
| DT_ACCOUNT_BALANCE | 750 | FULL |
| DT_BRANCH_PERFORMANCE | 20 | FULL |
| DT_DAILY_TRANSACTIONS | 103 | ADAPTIVE |
| DT_SUSPICIOUS_TRANSACTIONS | 1,331 | ADAPTIVE |

Configured target lag: 5 minutes.

Refresh mode was configured as AUTO. Snowflake selected
the effective refresh modes shown above.

## Reporting Layer

The platform exposes five business-facing reporting views.

| View | Business Purpose |
|---|---|
| VW_EXECUTIVE_SUMMARY | Executive transaction KPIs |
| VW_CUSTOMER_BALANCE | Customer-level balance analytics |
| VW_BRANCH_PERFORMANCE | Branch transaction performance |
| VW_DAILY_TRANSACTIONS | Daily transaction trends |
| VW_RISK_MONITORING | Rule-based transaction risk flags |

## Verified Business Metrics

Results after the CDC demonstrations:

| Metric | Value |
|---|---:|
| Total customers | 500 |
| Total accounts | 750 |
| Transacting accounts | 687 |
| Total branches | 20 |
| Total transactions | 10,001 |
| Successful transactions | 8,828 |
| Failed transactions | 889 |
| Transaction success rate | 88.27% |
| Total transaction amount | INR 516,317,988.76 |
| Average transaction amount | INR 51,626.64 |
| Flagged transactions | 1,331 |

Transaction amount includes all transaction statuses
and is not equivalent to bank revenue.

## Advanced Snowflake Concepts

The project includes practical exercises covering:

- Zero Copy Cloning
- Time Travel with BEFORE STATEMENT
- Historical value recovery
- UNDROP TABLE
- Query Profile analysis
- Micro-partition pruning
- Result cache configuration
- Warehouse auto-suspend and auto-resume

An isolated transaction clone containing 10,001 rows
was verified in the AUDIT schema.

## Audit and Monitoring

| Audit Object | Purpose |
|---|---|
| DATA_QUALITY_LOG | Validation execution history |
| RECONCILIATION_LOG | Source and target reconciliation |
| CDC_EXECUTION_LOG | CDC execution monitoring |
| CDC_TEST_BACKUP | Synthetic CDC test backup |
| TRANSACTIONS_CLONE | Isolated recovery demonstration |

Stored procedures:

- SP_RUN_DATA_QUALITY
- SP_PROCESS_TRANSACTION_CDC

## Cost Management

- Dedicated X-Small warehouse.
- Warehouse auto-suspend after 60 seconds.
- Conditional task execution based on stream data.
- Task suspended after demonstration.
- All four Dynamic Tables suspended after testing.

Suspended Dynamic Tables retain their materialized
results but do not automatically refresh.

The project does not claim zero cloud costs.

## Repository Structure

```text
banking-snowflake-analytics/
├── python/
│   └── generate_banking_data.py
├── sql/
│   ├── 01_setup/
│   ├── 03_ingestion/
│   ├── 08_advanced/
│   └── reference_ddl/
├── tests/
│   └── 01_validate_pipeline.sql
├── documentation/
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/sathyabilgates/banking-snowflake-analytics.git
cd banking-snowflake-analytics
```

Create a Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Generate the synthetic datasets:

```bash
mkdir -p data/raw data/incremental
python python/generate_banking_data.py
```

Review the setup and ingestion scripts under sql/.

The reference_ddl directory contains definitions
exported from the implemented Snowflake environment.

WARNING: Reference DDL files may contain CREATE OR
REPLACE statements. Do not execute them directly
against an existing database.

A complete fresh-environment deployment has not
been independently validated.

## Security and Data Privacy

- Synthetic banking data only.
- Generated CSV files excluded from version control.
- Python virtual environment excluded.
- Credential files and private keys excluded.
- No hardcoded cloud authentication credentials intended.
- Preliminary SQL secret-pattern scan completed.
- Original DDL exports verified using SHA256 checksums.

A pattern-based scan is not a comprehensive security
audit. Review all files before public deployment.

## Known Limitations

- Educational banking simulation, not a production bank.
- Account balances use simplified transaction rules.
- No double-entry accounting or settlement ledger.
- Risk flags use demonstration thresholds, not a
  validated fraud detection model.
- Standard Snowflake primary and foreign key constraints
  require additional validation for enforcement.
- CDC is implemented for the transaction table.
- Failure recovery and concurrency scenarios are not
  comprehensively tested.
- Dynamic Table refresh and scheduled CDC processing
  are currently suspended.
- Fresh deployment scripts require further testing.
- Performance observations use a small synthetic dataset.


## Technical Documentation

- [Architecture](documentation/ARCHITECTURE.md)
- [Data Dictionary](documentation/DATA_DICTIONARY.md)
- [Setup Guide](documentation/SETUP_GUIDE.md)
- [CDC Implementation](documentation/CDC_IMPLEMENTATION.md)
- [Data Quality Report](documentation/DATA_QUALITY_REPORT.md)
- [Advanced Snowflake](documentation/ADVANCED_SNOWFLAKE.md)
- [Test Results](documentation/TEST_RESULTS.md)
- [Security](SECURITY.md)
- [SQL Reference](sql/reference_ddl/README.md)

## Skills Demonstrated

SQL | Snowflake | Python | ETL | ELT | Data Warehousing |
Change Data Capture | Incremental Loading | Data Quality |
Data Reconciliation | Stored Procedures | MERGE |
Streams | Tasks | Dynamic Tables | Time Travel |
Zero Copy Cloning | Audit Logging | Cost Management

## Author

**Sathya Bilgates J**

Aspiring Data Engineer | Snowflake Developer | ETL Developer

- GitHub: https://github.com/sathyabilgates
- LinkedIn: https://www.linkedin.com/in/sathya-bilgates-sathya-bilgates-80aa35370

## Related Project

[E-Commerce End-to-End Data Engineering Platform](https://github.com/sathyabilgates/ecommerce-data-engineering-platform)

MySQL, Python, Azure Data Factory, Azure Data Lake,
Snowflake, CDC and Power BI.

---

Built as a hands-on data engineering portfolio project.

# Project Test Results

## Python Validation

- Source validation: 14/14 PASS.
- Python syntax compilation: PASS.
- Dependency consistency: PASS.

## Initial Ingestion

| Dataset | Loaded Records |
|---|---:|
| Customers | 500 |
| Branches | 20 |
| Accounts | 750 |
| Transactions | 10000 |

Transaction loading errors: 0.

Source amount: INR 516443476.18.
Target amount: INR 516443476.18.
Amount difference: 0.00.

## Data Quality

- Total checks: 15.
- Passed: 15.
- Failed: 0.

## Initial Reconciliation

- Matched records: 10000.
- Missing records: 0.
- Extra records: 0.
- Modified records: 0.
- Result: PASS.

## CDC Testing

Synthetic INSERT, UPDATE and DELETE demonstrated.

Manual MERGE reconciliation:

- RAW_MINUS_PROCESSED: 0.
- PROCESSED_MINUS_RAW: 0.

Automated CDC test:

- Transaction ID: 10002.
- Amount: INR 50000.
- Target status: SUCCESS.
- Target row verified.

## Reporting Results

- Transactions: 10001.
- Successful transactions: 8828.
- Failed transactions: 889.
- Success rate: 88.27 percent.
- Total amount: INR 516317988.76.
- Customer reporting rows: 500.

## Repository Validation

- Five schema exports.
- Original SQL lines: 960.
- Configured secret-pattern findings: 0.
- SHA256 verification: 5/5 PASS.

## Pending Validation

- Fresh environment deployment.
- Detailed task execution history.
- CDC exception and concurrency testing.
- Large-volume performance benchmarking.
- Detailed recovery query evidence.

Results represent a synthetic-data demonstration.

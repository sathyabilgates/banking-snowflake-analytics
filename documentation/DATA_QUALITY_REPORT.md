# Data Quality and Reconciliation

## Validation Rules

| Check | Description |
|---|---|
| DQ001 | Duplicate customer IDs |
| DQ002 | Duplicate branch IDs |
| DQ003 | Duplicate account IDs |
| DQ004 | Duplicate transaction IDs |
| DQ005 | Invalid account customer references |
| DQ006 | Invalid account branch references |
| DQ007 | Invalid transaction account references |
| DQ008 | Invalid transaction amounts |
| DQ009 | Invalid transaction types |
| DQ010 | Invalid transaction statuses |
| DQ011 | Duplicate or missing transaction references |
| DQ012 | Duplicate or missing account numbers |
| DQ013 | Invalid transaction modes |
| DQ014 | Transaction before account opening |
| DQ015 | Missing mandatory transaction fields |

## Automation

AUDIT.VW_DATA_QUALITY_CHECKS provides validation results.

AUDIT.SP_RUN_DATA_QUALITY executes checks and records
results in AUDIT.DATA_QUALITY_LOG.

Recorded result: 15 PASS, 0 FAIL.

## Reconciliation

Initial source CSV records were compared against
the RAW transaction table using a full outer join.

Results:

- Source records: 10000.
- Target records: 10000.
- Matched records: 10000.
- Missing records: 0.
- Extra records: 0.
- Modified records: 0.
- Amount difference: 0.00.

## Important Distinction

The initial CSV is a historical baseline.
After intentional CDC changes, differences between
that CSV and the current RAW table are expected.

Current CDC reconciliation compares RAW and PROCESSED.

FAILED transaction status represents a business outcome,
not necessarily an invalid data record.

## Limitations

The checks do not cover every possible data defect.
Empty-source safeguards, additional uniqueness rules
and broader business validation remain improvements.

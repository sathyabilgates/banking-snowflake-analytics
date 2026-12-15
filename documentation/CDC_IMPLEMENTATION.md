# Change Data Capture Implementation

## Source and Target

Source: BANKING_DB.RAW.TRANSACTIONS

Target: BANKING_DB.PROCESSED.TRANSACTIONS

Stream: BANKING_DB.RAW.TRANSACTIONS_STREAM

## Processing Design

1. Initialize the processed transaction snapshot.
2. Create a standard stream on the source table.
3. Capture subsequent source changes.
4. Read stream metadata.
5. Process changes using MERGE.
6. Record execution results in the audit table.

## Stream Metadata

- METADATA$ACTION: INSERT or DELETE.
- METADATA$ISUPDATE: identifies update-related records.
- METADATA$ROW_ID: unique row identifier.

An update is represented using DELETE and INSERT
records in a standard stream when applicable.

The implemented MERGE uses the INSERT image for
updates and handles non-update DELETE records.

Transaction IDs are assumed to remain immutable
and unique.

## MERGE Rules

- Matched DELETE: delete target record.
- Matched INSERT: update target record.
- Unmatched INSERT: insert target record.

## Stored Procedure

SP_PROCESS_TRANSACTION_CDC

Responsibilities:

- Generate a run identifier.
- Execute MERGE inside a transaction.
- Capture affected row count.
- Record execution status.
- Commit successful processing.
- Roll back failed processing.
- Attempt to log errors and propagate exceptions.

The failure path has not been comprehensively tested.

## Task Configuration

Task: TASK_PROCESS_TRANSACTIONS

- Warehouse: BANKING_WH.
- Schedule: one minute.
- Condition: SYSTEM$STREAM_HAS_DATA.
- Failure suspension threshold: three.

## Audit Table

AUDIT.CDC_EXECUTION_LOG

Tracks run identifiers, source and target names,
affected rows, execution status, start and end
timestamps and error messages.

## Operational Considerations

- Monitor stream staleness.
- Avoid concurrent consumption of the same stream.
- Monitor task execution history.
- Validate source key uniqueness.
- Maintain a controlled snapshot and stream boundary.
- Reconcile RAW and PROCESSED tables.
- Suspend automation when not required.

The task is suspended after the demonstration.

Hard deletes are used only for synthetic CDC testing.
Real banking systems generally require stronger
financial audit and reversal controls.

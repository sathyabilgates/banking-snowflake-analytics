# Snowflake Reference Definitions

Actual schema definitions exported using GET_DDL.

| File | Contents |
|---|---|
| 01_RAW_SCHEMA.sql.txt | Source tables, stream and file format |
| 02_PROCESSED_SCHEMA.sql.txt | Processed table, procedure and task |
| 03_AUDIT_SCHEMA.sql.txt | Audit tables, views and procedure |
| 04_CURATED_SCHEMA.sql.txt | Dynamic Tables |
| 05_REPORTING_SCHEMA.sql.txt | Reporting views |

The internal stage definition is maintained separately
under sql/03_ingestion.

WARNING: These files may contain CREATE OR REPLACE.

Do not execute them directly against a live database.

They are reference definitions, not a validated
deployment package.

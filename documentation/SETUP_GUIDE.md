# Setup and Execution Guide

## Prerequisites

- Snowflake account.
- Appropriate Snowflake role permissions.
- Python 3 and virtual environment support.
- Git.
- Ubuntu, WSL or compatible environment.

## Python Setup

Create and activate a virtual environment.

Install requirements.txt.

Create data/raw and data/incremental directories.

Run python/generate_banking_data.py.

## Snowflake Implementation Order

1. Review sql/01_setup/01_environment_setup.sql.
2. Create the project database, warehouse and schemas.
3. Create the four RAW tables from reviewed definitions.
4. Create the CSV file format and internal stage.
5. Upload the four generated CSV files.
6. Perform the initial COPY INTO operations.
7. Create audit tables, views and quality procedure.
8. Execute initial validation and reconciliation.
9. Create and initialize the PROCESSED table.
10. Create the transaction stream at a controlled boundary.
11. Create the CDC procedure.
12. Create the scheduled task.
13. Test synthetic incremental changes.
14. Create the four Dynamic Tables.
15. Create the reporting views.
16. Execute validation queries.
17. Perform isolated clone and recovery demonstrations.
18. Suspend automation when finished.

## Important Safety Notes

The reference_ddl directory contains exported definitions,
not an ordered deployment package.

Do not execute the entire reference export against
an existing environment.

Extract and review individual object definitions
before creating them in dependency order.

Account-level task permissions may require an
authorized administrator.

A fresh deployment has not been validated.

Do not modify unrelated databases or warehouses.

# Banking Data Dictionary

## RAW.CUSTOMERS

| Column | Data Type | Description |
|---|---|---|
| CUSTOMER_ID | NUMBER | Primary identifier |
| CUSTOMER_NAME | VARCHAR | Synthetic customer name |
| EMAIL | VARCHAR | Demonstration email |
| PHONE_NUMBER | VARCHAR | Demonstration phone identifier |
| GENDER | VARCHAR | Generated gender |
| DATE_OF_BIRTH | DATE | Synthetic birth date |
| CITY | VARCHAR | Customer city |
| STATE | VARCHAR | Customer state |
| REGISTRATION_DATE | DATE | Registration date |
| CUSTOMER_STATUS | VARCHAR | Customer status |
| CREATED_AT | TIMESTAMP_NTZ | Record creation timestamp |

## RAW.BRANCHES

| Column | Data Type | Description |
|---|---|---|
| BRANCH_ID | NUMBER | Primary identifier |
| BRANCH_NAME | VARCHAR | Branch name |
| IFSC_CODE | VARCHAR | Synthetic branch code |
| CITY | VARCHAR | Branch city |
| STATE | VARCHAR | Branch state |
| OPENING_DATE | DATE | Branch opening date |
| BRANCH_STATUS | VARCHAR | Branch status |
| CREATED_AT | TIMESTAMP_NTZ | Creation timestamp |

## RAW.ACCOUNTS

| Column | Data Type | Description |
|---|---|---|
| ACCOUNT_ID | NUMBER | Primary identifier |
| CUSTOMER_ID | NUMBER | Customer foreign key |
| BRANCH_ID | NUMBER | Branch foreign key |
| ACCOUNT_NUMBER | VARCHAR | Synthetic account number |
| ACCOUNT_TYPE | VARCHAR | Account category |
| OPENING_BALANCE | NUMBER(18,2) | Initial balance |
| ACCOUNT_STATUS | VARCHAR | Account status |
| ACCOUNT_OPEN_DATE | DATE | Account opening date |
| CREATED_AT | TIMESTAMP_NTZ | Creation timestamp |

## RAW.TRANSACTIONS

| Column | Data Type | Description |
|---|---|---|
| TRANSACTION_ID | NUMBER | Primary identifier |
| ACCOUNT_ID | NUMBER | Account foreign key |
| TRANSACTION_TYPE | VARCHAR | Transaction category |
| TRANSACTION_AMOUNT | NUMBER(18,2) | Transaction amount |
| TRANSACTION_DATE | TIMESTAMP_NTZ | Business timestamp |
| TRANSACTION_MODE | VARCHAR | Payment channel |
| TRANSACTION_STATUS | VARCHAR | Business status |
| REFERENCE_NUMBER | VARCHAR | Transaction reference |
| DESCRIPTION | VARCHAR | Transaction description |
| UPDATED_AT | TIMESTAMP_NTZ | Update timestamp |
| CREATED_AT | TIMESTAMP_NTZ | Creation timestamp |

## Relationships

- CUSTOMERS to ACCOUNTS: one-to-many.
- BRANCHES to ACCOUNTS: one-to-many.
- ACCOUNTS to TRANSACTIONS: one-to-many.

## Transaction Types

- DEPOSIT
- WITHDRAWAL
- TRANSFER_IN
- TRANSFER_OUT

## Transaction Statuses

- SUCCESS
- FAILED
- PENDING
- REVERSED

## Transaction Modes

- UPI
- ATM
- NEFT
- IMPS
- RTGS
- CASH
- CARD

Standard Snowflake primary, foreign and unique key
constraints are not enforced. SQL validation checks
are used to identify integrity violations.

Refer to the exported DDL for exact column lengths,
constraints and default expressions.

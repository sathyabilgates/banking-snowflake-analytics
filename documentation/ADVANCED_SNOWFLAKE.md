# Advanced Snowflake Features

## Dynamic Tables

The project implements:

- DT_ACCOUNT_BALANCE
- DT_BRANCH_PERFORMANCE
- DT_DAILY_TRANSACTIONS
- DT_SUSPICIOUS_TRANSACTIONS

Target lag: five minutes.

Configured refresh mode: AUTO.

Observed effective refresh modes:

- Account balance: FULL.
- Branch performance: FULL.
- Daily transactions: ADAPTIVE.
- Suspicious transactions: ADAPTIVE.

Target lag is a freshness objective, not a fixed
execution schedule or guaranteed refresh interval.

## Zero Copy Cloning

An isolated transaction clone was created in AUDIT.

Verified clone inventory: 10001 rows.

Cloning enables independent testing without initially
copying all underlying table data.

Subsequent changes can increase storage consumption.

## Time Travel

The demonstration covers historical queries using
BEFORE STATEMENT, historical value recovery and UNDROP.

Detailed recovery query outputs are not retained here.

Time Travel depends on retention settings.

## Query Profile

The learning exercise covers:

- Query execution operators.
- Micro-partition scanning and pruning.
- Query execution time.
- Result cache configuration.

No quantified performance improvement is claimed.

## Cost Management

BANKING_WH is X-Small with 60-second auto-suspend.

The CDC task and all four Dynamic Tables were suspended
after demonstration.

Suspended automation does not guarantee zero storage
or other account costs.

Dynamic Table results may become stale while suspended.

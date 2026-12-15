
import csv
import random

from datetime import date, datetime, timedelta
from decimal import Decimal
from pathlib import Path

from faker import Faker


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

fake = Faker("en_IN")

random.seed(42)
Faker.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "data" / "raw"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

NUM_CUSTOMERS = 500
NUM_BRANCHES = 20
NUM_ACCOUNTS = 750
NUM_TRANSACTIONS = 10000

DATA_END = datetime(2026, 12, 11, 23, 59, 59)
DATA_START = datetime(2026, 9, 1)

CITIES = [
    ("Chennai", "Tamil Nadu"),
    ("Coimbatore", "Tamil Nadu"),
    ("Madurai", "Tamil Nadu"),
    ("Dindigul", "Tamil Nadu"),
    ("Salem", "Tamil Nadu"),
    ("Trichy", "Tamil Nadu"),
    ("Bengaluru", "Karnataka"),
    ("Hyderabad", "Telangana"),
    ("Kochi", "Kerala"),
    ("Mumbai", "Maharashtra"),
    ("Pune", "Maharashtra"),
    ("Delhi", "Delhi"),
    ("Kolkata", "West Bengal"),
    ("Ahmedabad", "Gujarat"),
    ("Jaipur", "Rajasthan"),
    ("Tirunelveli", "Tamil Nadu"),
    ("Erode", "Tamil Nadu"),
    ("Tiruppur", "Tamil Nadu"),
    ("Thanjavur", "Tamil Nadu"),
    ("Vellore", "Tamil Nadu")
]


# ==========================================
# 2. COMMON FUNCTIONS
# ==========================================

def random_date(start, end):
    days = (end - start).days
    return start + timedelta(
        days=random.randint(0, days)
    )


def random_timestamp(start, end):
    seconds = int((end - start).total_seconds())

    return start + timedelta(
        seconds=random.randint(0, seconds)
    )


def money(minimum, maximum):
    return Decimal(
        random.randint(minimum * 100, maximum * 100)
    ) / Decimal("100")


def write_csv(filename, records):

    file_path = OUTPUT_DIR / filename

    with open(
        file_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(records[0].keys())
        )

        writer.writeheader()
        writer.writerows(records)

    print(f"{filename}: {len(records):,} records")


# ==========================================
# 3. GENERATE CUSTOMERS
# ==========================================

print("Generating customers...")

customers = []

for customer_id in range(1, NUM_CUSTOMERS + 1):

    city, state = random.choice(CITIES)

    customer = {
        "CUSTOMER_ID": customer_id,
        "CUSTOMER_NAME": fake.name(),
        "EMAIL": f"customer{customer_id}@example.com",
        "PHONE_NUMBER": f"DEMO{customer_id:010d}",
        "GENDER": random.choice([
            "MALE", "FEMALE", "OTHER"
        ]),
        "DATE_OF_BIRTH": random_date(
            date(1955, 1, 1),
            date(2003, 12, 31)
        ),
        "CITY": city,
        "STATE": state,
        "REGISTRATION_DATE": random_date(
            date(2015, 1, 1),
            date(2025, 12, 31)
        ),
        "CUSTOMER_STATUS": random.choices(
            ["ACTIVE", "INACTIVE"],
            weights=[95, 5],
            k=1
        )[0]
    }

    customers.append(customer)


# ==========================================
# 4. GENERATE BRANCHES
# ==========================================

print("Generating branches...")

branches = []

for branch_id in range(1, NUM_BRANCHES + 1):

    city, state = CITIES[branch_id - 1]

    branch = {
        "BRANCH_ID": branch_id,
        "BRANCH_NAME": f"{city} Main Branch",
        "IFSC_CODE": f"DEMO0{branch_id:06d}",
        "CITY": city,
        "STATE": state,
        "OPENING_DATE": random_date(
            date(1990, 1, 1),
            date(2014, 12, 31)
        ),
        "BRANCH_STATUS": "ACTIVE"
    }

    branches.append(branch)


# ==========================================
# 5. GENERATE BANK ACCOUNTS
# ==========================================

print("Generating accounts...")

accounts = []

account_balances = {}

for account_id in range(1, NUM_ACCOUNTS + 1):

    if account_id <= NUM_CUSTOMERS:
        customer = customers[account_id - 1]
    else:
        customer = random.choice(customers)

    opening_balance = money(5000, 500000)

    account = {
        "ACCOUNT_ID": account_id,
        "CUSTOMER_ID": customer["CUSTOMER_ID"],
        "BRANCH_ID": random.randint(1, NUM_BRANCHES),
        "ACCOUNT_NUMBER": f"DEMOACC{account_id:012d}",
        "ACCOUNT_TYPE": random.choices(
            ["SAVINGS", "CURRENT"],
            weights=[80, 20],
            k=1
        )[0],
        "OPENING_BALANCE": opening_balance,
        "ACCOUNT_STATUS": (
            "ACTIVE"
            if customer["CUSTOMER_STATUS"] == "ACTIVE"
            else "INACTIVE"
        ),
        "ACCOUNT_OPEN_DATE": random_date(
            customer["REGISTRATION_DATE"],
            date(2026, 8, 31)
        )
    }

    accounts.append(account)

    account_balances[account_id] = opening_balance


# ==========================================
# 6. GENERATE BANK TRANSACTIONS
# ==========================================

print("Generating transactions...")

transactions = []

active_accounts = [
    account for account in accounts
    if account["ACCOUNT_STATUS"] == "ACTIVE"
]

transaction_types = [
    "DEPOSIT",
    "WITHDRAWAL",
    "TRANSFER_IN",
    "TRANSFER_OUT"
]

transaction_modes = {
    "DEPOSIT": ["CASH", "NEFT", "IMPS"],
    "WITHDRAWAL": ["ATM", "CASH", "CARD"],
    "TRANSFER_IN": ["UPI", "NEFT", "IMPS", "RTGS"],
    "TRANSFER_OUT": ["UPI", "NEFT", "IMPS", "RTGS"]
}

# Generate timestamps in chronological order.

timestamps = sorted(
    random_timestamp(DATA_START, DATA_END)
    for _ in range(NUM_TRANSACTIONS)
)

for transaction_id, transaction_date in enumerate(
    timestamps,
    start=1
):

    account = random.choice(active_accounts)

    account_id = account["ACCOUNT_ID"]

    transaction_type = random.choices(
        transaction_types,
        weights=[35, 25, 20, 20],
        k=1
    )[0]

    transaction_mode = random.choice(
        transaction_modes[transaction_type]
    )

    if transaction_mode == "RTGS":
        amount = money(200000, 500000)

    elif random.random() < 0.03:
        amount = money(100001, 200000)

    else:
        amount = money(100, 25000)

    transaction_status = random.choices(
        ["SUCCESS", "FAILED", "PENDING", "REVERSED"],
        weights=[92, 5, 2, 1],
        k=1
    )[0]

    description = (
        transaction_type.replace("_", " ").title()
        + " via "
        + transaction_mode
    )

    # Prevent successful debits exceeding balance.

    if transaction_status == "SUCCESS":

        if transaction_type in [
            "DEPOSIT", "TRANSFER_IN"
        ]:

            account_balances[account_id] += amount

        else:

            if account_balances[account_id] >= amount:

                account_balances[account_id] -= amount

            else:

                transaction_status = "FAILED"
                description = "Insufficient balance"

    transaction = {
        "TRANSACTION_ID": transaction_id,
        "ACCOUNT_ID": account_id,
        "TRANSACTION_TYPE": transaction_type,
        "TRANSACTION_AMOUNT": amount,
        "TRANSACTION_DATE": transaction_date.strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "TRANSACTION_MODE": transaction_mode,
        "TRANSACTION_STATUS": transaction_status,
        "REFERENCE_NUMBER": f"TXN{transaction_id:012d}",
        "DESCRIPTION": description
    }

    transactions.append(transaction)


# ==========================================
# 7. EXPORT CSV FILES
# ==========================================

print("\n===== CSV EXPORT =====")

write_csv("customers.csv", customers)
write_csv("branches.csv", branches)
write_csv("accounts.csv", accounts)
write_csv("transactions.csv", transactions)


# ==========================================
# 8. SUMMARY
# ==========================================

total_records = (
    len(customers)
    + len(branches)
    + len(accounts)
    + len(transactions)
)

successful_transactions = sum(
    transaction["TRANSACTION_STATUS"] == "SUCCESS"
    for transaction in transactions
)

print("\n===== GENERATION SUMMARY =====")

print(f"Customers       : {len(customers):,}")
print(f"Branches        : {len(branches):,}")
print(f"Accounts        : {len(accounts):,}")
print(f"Transactions    : {len(transactions):,}")
print(f"Total Records   : {total_records:,}")
print(f"Successful TXNs : {successful_transactions:,}")
print(f"Output Folder   : {OUTPUT_DIR}")

print("\nBanking dataset generated successfully!")

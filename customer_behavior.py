import pandas as pd
from sqlalchemy import create_engine, text

# ============================================================
# STEP 1: LOAD CSV
# ============================================================
df = pd.read_csv("customer_shopping_behavior.csv")

print("\n========== ORIGINAL DATA ==========")
print(df.head())

print("\n========== DATA INFORMATION ==========")
df.info()

print("\n========== STATISTICAL INFORMATION ==========")
print(df.describe(include="all"))

# ============================================================
# STEP 2: CHECK MISSING VALUES
# ============================================================
print("\n========== MISSING VALUES BEFORE CLEANING ==========")
print(df.isnull().sum())

# ============================================================
# STEP 3: FILL MISSING REVIEW RATINGS
# ============================================================
df["Review Rating"] = (
    df.groupby("Category")["Review Rating"]
    .transform(
        lambda x: x.fillna(x.median())
    )
)

print("\n========== MISSING VALUES AFTER CLEANING ==========")
print(df.isnull().sum())

# ============================================================
# STEP 4: CLEAN COLUMN NAMES
# ============================================================
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ", "_")
df = df.rename(
    columns={
        "purchase_amount_(usd)": "purchase_amount"
    }
)

print("\n========== CLEANED COLUMN NAMES ==========")
print(df.columns.tolist())

# ============================================================
# STEP 5: CREATE AGE GROUP
# ============================================================
labels = [
    "Young Adult",
    "Adult",
    "Middle-aged",
    "Senior"
]

df["age_group"] = pd.qcut(
    df["age"],
    q=4,
    labels=labels
)

print("\n========== AGE GROUP ==========")
print(
    df[
        ["age", "age_group"]
    ].head(10)
)

# ============================================================
# STEP 6: CONVERT PURCHASE FREQUENCY TO DAYS
# ============================================================
frequency_mapping = {
    "Fortnightly": 14,
    "Weekly": 7,
    "Monthly": 30,
    "Quarterly": 90,
    "Bi-Weekly": 14,
    "Annually": 365,
    "Every 3 Months": 90
}

df["purchase_frequency_days"] = (
    df["frequency_of_purchases"]
    .map(frequency_mapping)
)

print("\n========== PURCHASE FREQUENCY ==========")
print(
    df[
        [
            "frequency_of_purchases",
            "purchase_frequency_days"
        ]
    ].head(10)
)

# ============================================================
# STEP 7: CHECK DISCOUNT AND PROMO CODE
# ============================================================
print("\n========== DISCOUNT / PROMO CODE ==========")
print(
    df[
        [
            "discount_applied",
            "promo_code_used"
        ]
    ].head(10)
)

same_values = (
    df["discount_applied"]
    == df["promo_code_used"]
).all()

print(
    "\nAre discount_applied and "
    "promo_code_used identical?"
)
print(same_values)

# ============================================================
# STEP 8: REMOVE REDUNDANT COLUMN
# ============================================================
if same_values:
    df = df.drop(
        "promo_code_used",
        axis=1
    )

print("\n========== FINAL COLUMNS ==========")
print(df.columns.tolist())

# ============================================================
# STEP 9: SQLITE CONFIGURATION (Replaced MySQL)
# ============================================================
# Using SQLite as it doesn't require a running background server in Colab
database_file = "customer_behaviors.db"

# ============================================================
# STEP 10 & 11: CREATE SQLITE ENGINE
# ============================================================
engine = create_engine(f"sqlite:///{database_file}")

# ============================================================
# STEP 12: TEST CONNECTION
# ============================================================
print("\n======================================")
print("Testing SQLite connection...")
print("======================================")

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("\nSUCCESS! Successfully connected to SQLite.")
except Exception as e:
    print("\nERROR: SQLite connection failed.")
    print(e)
    engine.dispose()
    raise SystemExit

# ============================================================
# STEP 13: UPLOAD DATA TO SQLITE
# ============================================================
table_name = "customer_data"
print("\n======================================")
print("Uploading data to SQLite...")
print("======================================")

try:
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False
    )
    print(f"\nSUCCESS! Data uploaded to table '{table_name}'.")
except Exception as e:
    print("\nERROR: Failed to upload data.")
    print(e)
    engine.dispose()
    raise SystemExit

# ============================================================
# STEP 14: READ DATA FROM SQLITE
# ============================================================
print("\n======================================")
print("Reading data from SQLite...")
print("====================================")

query = f"SELECT * FROM `{table_name}` LIMIT 5"

try:
    result_sqlite = pd.read_sql(query, engine)
    print("\n========== DATA FROM SQLITE ==========")
    print(result_sqlite)
except Exception as e:
    print("\nERROR: Failed to read data.")
    print(e)

# ============================================================
# STEP 15: COUNT SQLITE ROWS
# ============================================================
try:
    with engine.connect() as connection:
        result = connection.execute(text(f"SELECT COUNT(*) FROM `{table_name}`"))
        row_count = result.scalar()
        print("\n======================================")
        print(f"Total rows in SQLite: {row_count}")
except Exception as e:
    print("\nERROR: Could not count rows.")
    print(e)

# ============================================================
# STEP 16: CLOSE CONNECTION
# ============================================================
engine.dispose()
print("\n======================================")
print("SQLite connection closed.")
print("Program completed successfully!")
print("======================================")

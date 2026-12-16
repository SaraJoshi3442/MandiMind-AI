
import pandas as pd

from apps.api.app.database import SessionLocal
from apps.api.app.models.market_price import MarketPrice


CSV_PATH = "data/raw/mandi_prices.csv"


def ingest_mandi_data():

    print("Reading mandi price dataset...")

    # STEP 1: Extract data from CSV
    df = pd.read_csv(CSV_PATH)

    # STEP 2: Rename columns to match database model
    df = df.rename(columns={
        "State": "state",
        "District": "district",
        "Market": "market",
        "Commodity": "commodity",
        "Variety": "variety",
        "Grade": "grade",
        "Arrival_Date": "arrival_date",
        "Min_x0020_Price": "min_price",
        "Max_x0020_Price": "max_price",
        "Modal_x0020_Price": "modal_price"
    })

    # STEP 3: Clean text columns
    text_columns = [
        "state", "district", "market",
        "commodity", "variety", "grade"
    ]

    for column in text_columns:
        df[column] = df[column].apply(
            lambda value: value.strip() if isinstance(value, str) else None
        )

    # STEP 4: Convert dates
    df["arrival_date"] = pd.to_datetime(
        df["arrival_date"],
        format="%m/%d/%Y",
        errors="coerce"
    ).dt.date

    # STEP 5: Convert prices into numbers
    price_columns = ["min_price", "max_price", "modal_price"]

    for column in price_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # STEP 6: Remove incomplete records
    df = df.dropna(subset=[
        "state",
        "market",
        "commodity",
        "arrival_date",
        "modal_price"
    ])

    # STEP 7: Remove exact duplicates in CSV
    df = df.drop_duplicates()

    print("Cleaned records:", len(df))

    # STEP 8: Create database session
    db = SessionLocal()

    try:
        print("Starting database insertion...")

        # STEP 9: Convert DataFrame rows into dictionaries
        records = df.to_dict(orient="records")

        # STEP 10: Check which records already exist
        key_columns = [
            "state", "district", "market",
            "commodity", "variety", "grade",
            "arrival_date", "min_price",
            "max_price", "modal_price"
        ]

        existing_records = db.query(MarketPrice).all()

        existing_keys = {
            tuple(getattr(record, column) for column in key_columns)
            for record in existing_records
        }

        # STEP 11: Create only new database objects
        market_price_records = []

        for record in records:

            # Replace missing optional values with None
            record = {
                column: None if pd.isna(value) else value
                for column, value in record.items()
            }

            key = tuple(record[column] for column in key_columns)

            if key not in existing_keys:

                market_price_records.append(
                    MarketPrice(**record)
                )

                existing_keys.add(key)

        # STEP 12: Add new records to database session
        db.add_all(market_price_records)

        # STEP 13: Save records permanently
        db.commit()

        print("New records inserted:", len(market_price_records))

        # STEP 14: Display total database records
        total_records = db.query(MarketPrice).count()

        print("Total records in database:", total_records)

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# STEP 15: Run the function when this file is executed
if __name__ == "__main__":
    ingest_mandi_data()

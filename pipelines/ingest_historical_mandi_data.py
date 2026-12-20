
import pandas as pd

from apps.api.app.database import SessionLocal
from apps.api.app.models.market_price import MarketPrice


CSV_PATH = "data/raw/historical_mandi_prices.csv"


def ingest_historical_mandi_data():

    print("Reading historical mandi dataset...")

    # STEP 1: Read the CSV file
    df = pd.read_csv(CSV_PATH)

    print("Total records found:", len(df))

    # STEP 2: Rename columns to match database model
    df = df.rename(columns={
        "State": "state",
        "District": "district",
        "Market": "market",
        "Commodity": "commodity",
        "Variety": "variety",
        "Grade": "grade",
        "Arrival_Date": "arrival_date",
        "Min_Price": "min_price",
        "Max_Price": "max_price",
        "Modal_Price": "modal_price"
    })

    df = df.drop(columns=["Commodity_Code"])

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
        format="%d/%m/%Y",
        errors="coerce"
    ).dt.date

    # STEP 5: Convert prices into numbers
    price_columns = ["min_price", "max_price", "modal_price"]

    for column in price_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # STEP 6: Remove records missing essential information
    df = df.dropna(subset=[
        "state",
        "market",
        "commodity",
        "arrival_date",
        "modal_price"
    ])

    # STEP 7: Remove duplicates within the CSV
    df = df.drop_duplicates()

    print("Cleaned records:", len(df))

    # STEP 8: Connect to database
    db = SessionLocal()

    try:
        print("Starting database insertion...")

        # STEP 9: Define columns used to identify a record
        key_columns = [
            "state", "district", "market",
            "commodity", "variety", "grade",
            "arrival_date", "min_price",
            "max_price", "modal_price"
        ]

        # STEP 10: Fetch existing database records
        existing_records = db.query(MarketPrice).all()

        existing_keys = {
            tuple(getattr(record, column) for column in key_columns)
            for record in existing_records
        }

        # STEP 11: Insert only new records
        inserted_count = 0

        for _, row in df.iterrows():

            record = {
                column: None if pd.isna(value) else value
                for column, value in row.to_dict().items()
            }

            key = tuple(record[column] for column in key_columns)

            if key not in existing_keys:

                market_price = MarketPrice(**record)

                db.add(market_price)

                existing_keys.add(key)

                inserted_count += 1

        # STEP 12: Save changes
        db.commit()

        print("New records inserted:", inserted_count)

        total_records = db.query(MarketPrice).count()

        print("Total records in database:", total_records)

    except Exception as e:
        db.rollback()
        print("Error occurred:", e)
        raise

    finally:
        db.close()


# STEP 13: Execute the function
if __name__ == "__main__":
    ingest_historical_mandi_data()

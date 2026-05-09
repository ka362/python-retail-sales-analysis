import pandas as pd


def clean_data(df):
    print("\nStarting data cleaning...")

    # 1. Remove extra spaces from all text columns
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].astype(str).str.strip()

    # 2. Replace blank values with NaN
    df.replace("", pd.NA, inplace=True)

    # 3. Fill missing values
    df["city"] = df["city"].fillna("Unknown")
    df["payment_mode"] = df["payment_mode"].fillna("Unknown")

    # 4. Remove rows where customer name is missing
    df = df.dropna(subset=["customer_name"])

    # 5. Remove duplicate rows
    df = df.drop_duplicates()

    # 6. Convert date column
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

    # 7. Convert number columns
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df["sales"] = pd.to_numeric(df["sales"], errors="coerce")
    df["profit"] = pd.to_numeric(df["profit"], errors="coerce")

    # 8. Remove invalid rows after conversion
    df = df.dropna(subset=["order_date", "quantity", "unit_price", "sales", "profit"])

    # 9. Remove negative profit
    df = df[df["profit"] >= 0]

    print("Data cleaning completed")
    print("Final shape:", df.shape)

    return df
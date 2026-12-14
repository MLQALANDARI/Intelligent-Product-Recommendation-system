"""Inspect and perform the initial cleaning of the Online Retail dataset."""

from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data" / "online+retail" / "Online Retail.xlsx"


def load_dataset(file_path: Path = DATA_FILE) -> pd.DataFrame:
    """Load the Excel dataset."""
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}\n"
            "Place 'Online Retail.xlsx' inside data/online+retail/."
        )
    return pd.read_excel(file_path)


def inspect_dataset(df: pd.DataFrame) -> None:
    """Display basic information about the original dataset."""
    print("\n=== DATASET PREVIEW ===")
    print(df.head())

    print("\n=== DATASET SHAPE ===")
    print(df.shape)

    print("\n=== DATASET INFORMATION ===")
    df.info()

    print("\n=== MISSING VALUES ===")
    missing_values = df.isnull().sum()
    print(missing_values)

    print("\n=== MISSING VALUE PERCENTAGE ===")
    missing_percentage = (df.isnull().sum() / len(df)) * 100
    print(missing_percentage)


def clean_initial_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create a cleaned copy by removing rows without CustomerID
    and removing duplicate rows.
    """
    clean_df = df.copy()

    print("\n=== MISSING CUSTOMER IDs ===")
    print(clean_df["CustomerID"].isnull().sum())

    clean_df = clean_df.dropna(subset=["CustomerID"]).copy()

    print("\n=== DUPLICATE ROWS ===")
    duplicate_count = clean_df.duplicated().sum()
    print(duplicate_count)

    clean_df = clean_df.drop_duplicates().copy()

    print("\n=== CLEANING SUMMARY ===")
    print("Before cleaning:", df.shape)
    print("After cleaning:", clean_df.shape)
    print("Remaining missing CustomerID:", clean_df["CustomerID"].isnull().sum())
    print("Remaining duplicates:", clean_df.duplicated().sum())

    return clean_df


def inspect_invalid_values(clean_df: pd.DataFrame) -> None:
    """Inspect unusual quantity and unit-price values without removing them."""
    print("\n=== QUANTITY <= 0 ===")
    print((clean_df["Quantity"] <= 0).sum())

    print("\n=== UNIT PRICE <= 0 ===")
    print((clean_df["UnitPrice"] <= 0).sum())

    print("\n=== ROWS WITH QUANTITY <= 0 ===")
    print(clean_df.loc[clean_df["Quantity"] <= 0].head(10))

    print("\n=== ROWS WITH UNIT PRICE <= 0 ===")
    print(clean_df.loc[clean_df["UnitPrice"] <= 0].head(10))


def inspect_cancelled_transactions(clean_df: pd.DataFrame) -> None:
    """Identify cancelled invoices using invoice numbers beginning with C."""
    cancelled_mask = clean_df["InvoiceNo"].astype(str).str.startswith("C")
    cancelled_transactions = clean_df.loc[cancelled_mask]

    print("\n=== CANCELLED TRANSACTIONS ===")
    print("Cancelled transaction rows:", len(cancelled_transactions))

    cancelled_invoices = cancelled_transactions["InvoiceNo"].dropna().unique()
    print("Cancelled invoices:", cancelled_invoices)
    

def inspect_transaction_dates(clean_df: pd.DataFrame) -> None:
    """Display the first and last transaction dates."""
    dates = pd.to_datetime(clean_df["InvoiceDate"], errors="coerce")

    print("\n=== TRANSACTION DATE RANGE ===")
    print("First transaction:", dates.min())
    print("Last transaction:", dates.max())



def filter_cancelled_transactions(clean_df):
    """
    Remove cancelled transactions from the dataset.
    """

    cancelled_mask = (
        clean_df["InvoiceNo"]
        .astype(str)
        .str.startswith("C")
    )

    filtered_df = clean_df[~cancelled_mask].copy()

    print("\n--- Cancelled Transactions Filtering ---")
    print("Rows before filtering:", len(clean_df))
    print("Rows after filtering:", len(filtered_df))
    print("Removed rows:", len(clean_df) - len(filtered_df))

    return filtered_df

def filter_invalid_values(df):
    """
    Keep transactions with positive quantity and unit price.
    """

    filtered_df = df[
        (df["Quantity"] > 0) &
        (df["UnitPrice"] > 0)
    ].copy()

    print("\n--- Invalid Values Filtering ---")
    print("Rows before filtering:", len(df))
    print("Rows after filtering:", len(filtered_df))
    print("Removed rows:", len(df) - len(filtered_df))
    return filtered_df

def calculate_total_price(df):
    """
    Calculate the total price for each transaction.
    """

    df = df.copy()

    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

    print("\n--- TOTAL PRICE CALCULATION ---")
    print(df[["Quantity", "UnitPrice", "TotalPrice"]].head())

    return df

def calculate_customer_spending(df):
    """
    Calculate the total spending for each customer.
    """

    customer_spending = (
        df.groupby("CustomerID")["TotalPrice"]
        .sum()
        .reset_index()
    )

    customer_spending.rename(
        columns={"TotalPrice": "TotalSpending"},
        inplace=True
    )

    print("\n--- CUSTOMER SPENDING ---")
    print(customer_spending.head())

    return customer_spending



def main() -> None:
    # Step 1: Load dataset
    df = load_dataset()

    # Step 2: Inspect original dataset
    inspect_dataset(df)

    # Step 3: Initial cleaning
    clean_df = clean_initial_data(df)

    # Step 4: Inspect unusual values
    inspect_invalid_values(clean_df)

    # Step 5: Inspect cancelled transactions
    inspect_cancelled_transactions(clean_df)

    # Step 6: Inspect transaction dates
    inspect_transaction_dates(clean_df)

    # Step 7: Remove cancelled transactions
    filtered_df = filter_cancelled_transactions(clean_df)

    # Step 8: Remove invalid values
    filtered_df = filter_invalid_values(filtered_df)
    
    filtered_df = calculate_total_price(filtered_df)
    
    customer_spending = calculate_customer_spending(filtered_df)

    print("\n=== FINAL DATASET ===")
    print("Final dataset shape:", filtered_df.shape)


if __name__ == "__main__":
    main()




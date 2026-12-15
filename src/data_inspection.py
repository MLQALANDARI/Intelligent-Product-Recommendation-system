
"""Data processing and recommendation system using Online Retail dataset."""

from pathlib import Path

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


# ==================================================
# PROJECT PATHS
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "online+retail"
    / "Online Retail.xlsx"
)


# ==================================================
# 1. LOAD DATASET
# ==================================================

def load_dataset(file_path=DATA_FILE):
    """Load the Online Retail Excel dataset."""

    df = pd.read_excel(file_path)

    print("\n--- DATASET LOADED ---")
    print(df.head())

    return df


# ==================================================
# 2. INSPECT DATASET
# ==================================================

def inspect_dataset(df):
    """Inspect dataset structure and missing values."""

    print("\n--- DATASET PREVIEW ---")
    print(df.head())

    print("\n--- DATASET SHAPE ---")
    print(df.shape)

    print("\n--- DATASET INFORMATION ---")
    df.info()

    print("\n--- MISSING VALUES ---")
    print(df.isnull().sum())

    print("\n--- MISSING VALUE PERCENTAGE ---")
    print((df.isnull().mean() * 100).round(2))


# ==================================================
# 3. INITIAL DATA CLEANING
# ==================================================

def clean_initial_data(df):
    """Remove missing CustomerID values and duplicates."""

    clean_df = df.copy()

    clean_df = clean_df.dropna(subset=["CustomerID"])

    clean_df = clean_df.drop_duplicates()

    print("\n--- INITIAL DATA CLEANING ---")
    print("Original shape:", df.shape)
    print("Cleaned shape:", clean_df.shape)

    return clean_df


# ==================================================
# 4. INSPECT INVALID VALUES
# ==================================================

def inspect_invalid_values(df):
    """Inspect invalid Quantity and UnitPrice values."""

    print("\n--- INVALID VALUES ---")

    print(
        "Quantity <= 0:",
        (df["Quantity"] <= 0).sum()
    )

    print(
        "UnitPrice <= 0:",
        (df["UnitPrice"] <= 0).sum()
    )


# ==================================================
# 5. INSPECT CANCELLED TRANSACTIONS
# ==================================================

def inspect_cancelled_transactions(df):
    """Identify cancelled transactions."""

    cancelled_mask = (
        df["InvoiceNo"]
        .astype(str)
        .str.startswith("C")
    )

    cancelled_df = df[cancelled_mask]

    print("\n--- CANCELLED TRANSACTIONS ---")
    print("Cancelled rows:", len(cancelled_df))

    return cancelled_df


# ==================================================
# 6. INSPECT TRANSACTION DATES
# ==================================================

def inspect_transaction_dates(df):
    """Display the transaction date range."""

    print("\n--- TRANSACTION DATES ---")

    print("First date:", df["InvoiceDate"].min())
    print("Last date:", df["InvoiceDate"].max())


# ==================================================
# 7. FILTER CANCELLED TRANSACTIONS
# ==================================================

def filter_cancelled_transactions(df):
    """Remove cancelled transactions."""

    cancelled_mask = (
        df["InvoiceNo"]
        .astype(str)
        .str.startswith("C")
    )

    filtered_df = df[~cancelled_mask].copy()

    print("\n--- AFTER REMOVING CANCELLATIONS ---")
    print(filtered_df.shape)

    return filtered_df


# ==================================================
# 8. FILTER INVALID VALUES
# ==================================================

def filter_invalid_values(df):
    """Keep only positive quantities and prices."""

    filtered_df = df[
        (df["Quantity"] > 0)
        & (df["UnitPrice"] > 0)
    ].copy()

    print("\n--- AFTER FILTERING INVALID VALUES ---")
    print(filtered_df.shape)

    return filtered_df


# ==================================================
# 9. CALCULATE TOTAL PRICE
# ==================================================

def calculate_total_price(df):
    """Calculate total price for each transaction."""

    df = df.copy()

    df["TotalPrice"] = (
        df["Quantity"] * df["UnitPrice"]
    )

    print("\n--- TOTAL PRICE ---")
    print(df.head())

    return df


# ==================================================
# 10. CALCULATE CUSTOMER SPENDING
# ==================================================

def calculate_customer_spending(df):
    """Calculate total spending for each customer."""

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


# ==================================================
# 11. GET TOP CUSTOMERS
# ==================================================

def get_top_customers(customer_spending):
    """Find the ten customers with highest spending."""

    top_customers = (
        customer_spending
        .sort_values(
            by="TotalSpending",
            ascending=False
        )
        .head(10)
        .reset_index(drop=True)
    )

    print("\n--- TOP 10 CUSTOMERS ---")
    print(top_customers)

    return top_customers


# ==================================================
# 12. CREATE CUSTOMER-PRODUCT MATRIX
# ==================================================

def create_customer_product_matrix(df):
    """Create a customer-product interaction matrix."""

    customer_product_matrix = df.pivot_table(
        index="CustomerID",
        columns="StockCode",
        values="Quantity",
        aggfunc="sum",
        fill_value=0
    )

    print("\n--- CUSTOMER PRODUCT MATRIX ---")
    print(customer_product_matrix.shape)
    print(customer_product_matrix.head())

    return customer_product_matrix


# ==================================================
# 13. CALCULATE CUSTOMER SIMILARITY
# ==================================================

def calculate_customer_similarity(customer_product_matrix):
    """Calculate cosine similarity between customers."""

    similarity_matrix = cosine_similarity(
        customer_product_matrix
    )

    print("\n--- CUSTOMER SIMILARITY MATRIX ---")
    print(similarity_matrix.shape)
    print(similarity_matrix[:5, :5])

    return similarity_matrix


# ==================================================
# 14. FIND SIMILAR CUSTOMERS
# ==================================================

def get_similar_customers(
    customer_product_matrix,
    similarity_matrix,
    customer_id,
    n=5
):
    """Find the most similar customers."""

    if customer_id not in customer_product_matrix.index:
        raise ValueError(
            f"Customer {customer_id} does not exist."
        )

    customer_index = (
        customer_product_matrix.index.get_loc(customer_id)
    )

    similarity_scores = similarity_matrix[customer_index]

    similar_indices = similarity_scores.argsort()[::-1]

    similar_indices = [
        index
        for index in similar_indices
        if index != customer_index
    ][:n]

    similar_customers = pd.DataFrame({
        "CustomerID": customer_product_matrix.index[
            similar_indices
        ],
        "Similarity": similarity_scores[similar_indices]
    })

    print("\n--- SIMILAR CUSTOMERS ---")
    print(similar_customers)

    return similar_customers


# ==================================================
# 15. RECOMMEND PRODUCTS
# ==================================================

def recommend_products(
    df,
    customer_product_matrix,
    similar_customers,
    customer_id,
    n=5
):
    """Recommend products using similar customers' purchases."""

    if customer_id not in customer_product_matrix.index:
        raise ValueError(
            f"Customer {customer_id} does not exist."
        )

    if similar_customers.empty:
        print("\nNo similar customers found.")
        return pd.DataFrame(
            columns=[
                "StockCode",
                "Description",
                "RecommendationScore"
            ]
        )

    # Get similar customer IDs
    similar_customer_ids = (
        similar_customers["CustomerID"].tolist()
    )

    # Get similarity scores
    similarity_scores = dict(
        zip(
            similar_customers["CustomerID"],
            similar_customers["Similarity"]
        )
    )

    # Get purchases of similar customers
    similar_purchases = df[
        df["CustomerID"].isin(similar_customer_ids)
    ].copy()

    # Calculate weighted recommendation scores
    similar_purchases["RecommendationScore"] = (
        similar_purchases["Quantity"]
        * similar_purchases["CustomerID"].map(
            similarity_scores
        )
    )

    # Calculate score for each product
    product_scores = (
        similar_purchases
        .groupby("StockCode")["RecommendationScore"]
        .sum()
        .reset_index()
    )

    # Find products already purchased by target customer
    purchased_products = customer_product_matrix.loc[
        customer_id
    ]

    purchased_products = purchased_products[
        purchased_products > 0
    ].index

    # Remove previously purchased products
    product_scores = product_scores[
        ~product_scores["StockCode"].isin(
            purchased_products
        )
    ]

    # Sort and select top recommendations
    recommendations = (
        product_scores
        .sort_values(
            by="RecommendationScore",
            ascending=False
        )
        .head(n)
        .reset_index(drop=True)
    )

    # Add product descriptions
    descriptions = (
        df.groupby("StockCode")["Description"]
        .first()
    )

    recommendations["Description"] = (
        recommendations["StockCode"].map(descriptions)
    )

    recommendations = recommendations[
        [
            "StockCode",
            "Description",
            "RecommendationScore"
        ]
    ]

    print("\n--- PRODUCT RECOMMENDATIONS ---")
    print(recommendations)

    return recommendations


# ==================================================
# MAIN PIPELINE
# ==================================================

def main():
    """Run the complete recommendation pipeline."""

    # Load and inspect dataset
    df = load_dataset()

    inspect_dataset(df)

    # Initial cleaning
    clean_df = clean_initial_data(df)

    inspect_invalid_values(clean_df)

    inspect_cancelled_transactions(clean_df)

    inspect_transaction_dates(clean_df)

    # Filter transactions
    filtered_df = filter_cancelled_transactions(clean_df)

    filtered_df = filter_invalid_values(filtered_df)

    # Calculate total price
    filtered_df = calculate_total_price(filtered_df)

    # Customer spending
    customer_spending = calculate_customer_spending(
        filtered_df
    )

    top_customers = get_top_customers(
        customer_spending
    )

    # Customer-product matrix
    customer_product_matrix = (
        create_customer_product_matrix(filtered_df)
    )

    # Customer similarity
    similarity_matrix = calculate_customer_similarity(
        customer_product_matrix
    )

    # Find similar customers
    customer_id = 12346

    similar_customers = get_similar_customers(
        customer_product_matrix,
        similarity_matrix,
        customer_id=customer_id,
        n=5
    )

    # Recommend products
    recommendations = recommend_products(
        filtered_df,
        customer_product_matrix,
        similar_customers,
        customer_id=customer_id,
        n=5
    )


if __name__ == "__main__":
    main()

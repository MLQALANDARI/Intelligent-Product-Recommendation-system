"""Data loading, cleaning, collaborative filtering, and evaluation."""
from pathlib import Path
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data" / "online+retail" / "Online Retail.xlsx"


def load_dataset(file_path: Path = DATA_FILE) -> pd.DataFrame:
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}\n"
            "Place Online Retail.xlsx in data/online+retail/."
        )
    return pd.read_excel(file_path)


def inspect_dataset(df: pd.DataFrame) -> None:
    print("\\n=== DATASET PREVIEW ===")
    print(df.head())
    print("\\nShape:", df.shape)
    print("\\nMissing values:\\n", df.isna().sum())


def clean_initial_data(df: pd.DataFrame) -> pd.DataFrame:
    required = {"InvoiceNo", "StockCode", "Description", "Quantity",
                "InvoiceDate", "UnitPrice", "CustomerID"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    result = df.dropna(subset=["CustomerID", "StockCode", "Description"]).copy()
    result = result.drop_duplicates()
    result["CustomerID"] = result["CustomerID"].astype(str).str.replace(r"\\.0$", "", regex=True)
    result["StockCode"] = result["StockCode"].astype(str)
    result["InvoiceDate"] = pd.to_datetime(result["InvoiceDate"], errors="coerce")
    result = result.dropna(subset=["InvoiceDate"])
    return result


def filter_cancelled_transactions(df: pd.DataFrame) -> pd.DataFrame:
    return df[~df["InvoiceNo"].astype(str).str.startswith("C")].copy()


def filter_invalid_values(df: pd.DataFrame) -> pd.DataFrame:
    return df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)].copy()


def calculate_total_price(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()
    result["TotalPrice"] = result["Quantity"] * result["UnitPrice"]
    return result


def calculate_customer_spending(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("CustomerID", as_index=False)["TotalPrice"]
              .sum().rename(columns={"TotalPrice": "TotalSpending"})
              .sort_values("TotalSpending", ascending=False))


def get_top_customers(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return calculate_customer_spending(df).head(n)


def create_customer_product_matrix(df: pd.DataFrame) -> pd.DataFrame:
    return df.pivot_table(index="CustomerID", columns="StockCode",
                          values="Quantity", aggfunc="sum", fill_value=0)


def calculate_customer_similarity(matrix: pd.DataFrame) -> pd.DataFrame:
    scores = cosine_similarity(matrix)
    return pd.DataFrame(scores, index=matrix.index, columns=matrix.index)


def get_similar_customers(similarity: pd.DataFrame, customer_id: str,
                          n: int = 5) -> pd.DataFrame:
    customer_id = str(customer_id)
    if customer_id not in similarity.index:
        raise ValueError(f"CustomerID {customer_id} is not in the matrix.")
    scores = similarity.loc[customer_id].drop(index=customer_id)
    scores = scores[scores > 0].sort_values(ascending=False).head(n)
    return scores.rename_axis("CustomerID").reset_index(name="Similarity")


def recommend_products(df: pd.DataFrame, matrix: pd.DataFrame,
                       similar_customers: pd.DataFrame, customer_id: str,
                       n: int = 5) -> pd.DataFrame:
    customer_id = str(customer_id)
    if customer_id not in matrix.index:
        raise ValueError(f"CustomerID {customer_id} is not in the matrix.")
    if similar_customers.empty:
        return pd.DataFrame(columns=["StockCode", "Description", "RecommendationScore"])

    already_bought = set(matrix.columns[matrix.loc[customer_id] > 0])
    neighbor_weights = dict(zip(similar_customers["CustomerID"].astype(str),
                                similar_customers["Similarity"]))
    candidates = df[df["CustomerID"].astype(str).isin(neighbor_weights)].copy()
    if candidates.empty:
        return pd.DataFrame(columns=["StockCode", "Description", "RecommendationScore"])

    candidates["Similarity"] = candidates["CustomerID"].astype(str).map(neighbor_weights)
    candidates["RecommendationScore"] = candidates["Quantity"] * candidates["Similarity"]
    recommendations = (candidates.groupby("StockCode", as_index=False)
                       ["RecommendationScore"].sum())
    recommendations = recommendations[~recommendations["StockCode"].isin(already_bought)]
    descriptions = (df.drop_duplicates("StockCode")
                    .set_index("StockCode")["Description"])
    recommendations["Description"] = recommendations["StockCode"].map(descriptions)
    return (recommendations.sort_values("RecommendationScore", ascending=False)
            .head(n).reset_index(drop=True)
            [["StockCode", "Description", "RecommendationScore"]])


def run_pipeline(customer_id: str = "12346", number_of_neighbors: int = 5,
                 number_of_recommendations: int = 5) -> None:
    df = load_dataset()
    print("Original dataset shape:", df.shape)
    inspect_dataset(df)

    df = clean_initial_data(df)
    df = filter_cancelled_transactions(df)
    df = filter_invalid_values(df)
    df = calculate_total_price(df)

    print("\\nCleaned dataset shape:", df.shape)
    print("\\n=== TOP CUSTOMERS ===")
    print(get_top_customers(df, 10).to_string(index=False))

    matrix = create_customer_product_matrix(df)
    print("\\nCustomer-Product Matrix shape:", matrix.shape)

    similarity = calculate_customer_similarity(matrix)
    similar = get_similar_customers(similarity, customer_id, number_of_neighbors)
    print(f"\\n=== SIMILAR CUSTOMERS FOR {customer_id} ===")
    print(similar.to_string(index=False) if not similar.empty else "No similar customers found.")

    recommendations = recommend_products(
        df, matrix, similar, customer_id, number_of_recommendations
    )
    print(f"\\n=== RECOMMENDED PRODUCTS FOR {customer_id} ===")
    print(recommendations.to_string(index=False) if not recommendations.empty
          else "No recommendations available for this customer.")

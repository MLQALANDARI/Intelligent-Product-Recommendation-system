import pandas as pd
from src.data_inspection import (
    clean_initial_data, filter_cancelled_transactions, filter_invalid_values,
    calculate_total_price, create_customer_product_matrix,
    calculate_customer_similarity, get_similar_customers, recommend_products
)


def sample_data():
    return pd.DataFrame({
        "InvoiceNo": ["1", "2", "3", "4", "C5"],
        "StockCode": ["A", "B", "A", "C", "D"],
        "Description": ["Item A", "Item B", "Item A", "Item C", "Item D"],
        "Quantity": [2, 3, 4, 1, 5],
        "InvoiceDate": pd.to_datetime(["2011-01-01", "2011-01-02",
                                       "2011-01-03", "2011-01-04", "2011-01-05"]),
        "UnitPrice": [2, 3, 2, 5, 1],
        "CustomerID": [ "10", "10", "20", "20", "30" ]
    })


def test_cleaning_and_recommendation():
    df = clean_initial_data(sample_data())
    df = filter_cancelled_transactions(df)
    df = filter_invalid_values(df)
    df = calculate_total_price(df)
    matrix = create_customer_product_matrix(df)
    similarity = calculate_customer_similarity(matrix)
    similar = get_similar_customers(similarity, "10", n=2)
    result = recommend_products(df, matrix, similar, "10", n=5)
    assert "TotalPrice" in df.columns
    assert "A" not in set(result["StockCode"])

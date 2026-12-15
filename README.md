# Intelligent Product Recommendation System

A Python-based recommendation system that uses **Customer-Based Collaborative Filtering** to recommend products based on customer purchasing behavior.

## Project Overview

This project analyzes the Online Retail dataset and builds a product recommendation system using customer purchase history.

It identifies customers with similar purchasing patterns and recommends products that similar customers have purchased but the target customer has not.

## Objectives

- Explore and understand retail transaction data.
- Clean and preprocess the dataset.
- Analyze customer purchasing behavior.
- Build a Customer-Product Matrix.
- Calculate customer similarity using Cosine Similarity.
- Identify similar customers.
- Recommend products based on similar customers' purchases.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- OpenPyXL

## Dataset

The project uses the **Online Retail Dataset** from the UCI Machine Learning Repository.

The dataset contains retail transactions, including:

- Invoice Number
- Stock Code
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

**Note:** The dataset is not included in this repository. Place the downloaded Excel file in the following directory:

```text
data/online+retail/Online Retail.xlsx
```

## Project Structure

```text
Intelligent-Product-Recommendation-system/
│
├── data/
│   └── online+retail/
│       └── Online Retail.xlsx
│
├── src/
│   ├── __init__.py
│   └── data_inspection.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Project Workflow

1. Load the dataset.
2. Inspect the data structure and quality.
3. Handle missing values and duplicate records.
4. Remove cancelled transactions.
5. Filter invalid quantities and prices.
6. Calculate total transaction values.
7. Analyze customer spending.
8. Create a Customer-Product Matrix.
9. Calculate Cosine Similarity between customers.
10. Find the most similar customers.
11. Generate product recommendations.

## Recommendation Method

This project uses **Customer-Based Collaborative Filtering**.

The system:

1. Compares customers based on their purchase history.
2. Measures similarity using Cosine Similarity.
3. Finds customers with similar purchasing patterns.
4. Identifies products purchased by similar customers.
5. Excludes products already purchased by the target customer.
6. Ranks recommended products using a similarity-weighted score.

## Installation

Clone the repository:

```bash
git clone https://github.com/MLQALANDARI/Intelligent-Product-Recommendation-system.git
```

Navigate to the project directory:

```bash
cd Intelligent-Product-Recommendation-system
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Project

After placing the dataset in the correct directory, run:

```bash
python main.py
```

## Current Progress

- [x] Data loading and inspection
- [x] Data cleaning
- [x] Transaction filtering
- [x] Customer spending analysis
- [x] Customer-Product Matrix
- [x] Customer similarity calculation
- [x] Similar customer identification
- [x] Initial product recommendation function
- [ ] Testing and evaluating recommendations
- [ ] Further improvements

## Author

**Mohammad Jafar Qalandari**

GitHub: [@MLQALANDARI](https://github.com/MLQALANDARI)

---

*This project is part of my journey in learning Machine Learning and building practical AI projects.*

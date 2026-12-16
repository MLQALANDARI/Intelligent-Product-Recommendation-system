# Intelligent Product Recommendation System

A Python project that recommends products using **Customer-Based Collaborative Filtering**.

## How it works
1. Loads the UCI Online Retail Excel dataset.
2. Removes rows without customer/product information and duplicate rows.
3. Removes cancelled invoices and non-positive quantities/prices.
4. Builds a Customer-Product Matrix.
5. Calculates customer similarity using Cosine Similarity.
6. Finds customers with similar purchase patterns.
7. Recommends products purchased by similar customers but not yet purchased by the target customer.

The recommendation score is a simple baseline: the sum of each neighbor's purchased quantity multiplied by that neighbor's similarity. It is a learning project baseline, not proof of recommendation quality.

## Project structure
```text
intelligent_product_recommendation_system/
├── data/online+retail/       # Put Online Retail.xlsx here (not uploaded to GitHub)
├── src/
│   ├── __init__.py
│   └── data_inspection.py
├── tests/
│   └── test_recommender.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup
```bash
python -m pip install -r requirements.txt
```

Put `Online Retail.xlsx` in `data/online+retail/`, then run:
```bash
python main.py
```

Run tests:
```bash
python -m pytest
```

## Notes
- The dataset is not included because it is large; download it from the UCI Machine Learning Repository.
- The current algorithm is a baseline. A future improvement is a time-based train/test evaluation using Precision@K and Recall@K.

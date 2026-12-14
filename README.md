
# Intelligent Product Recommendation System

## Project Overview

This project aims to build an Intelligent Product Recommendation System using Python, Pandas, and Machine Learning techniques.

The project uses the Online Retail dataset to analyze customer purchasing behavior and develop a recommendation system based on customer-product interactions.

The current development phase focuses on data inspection, cleaning, preprocessing, and customer spending analysis.

## Dataset

This project uses the [Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail) from the UCI Machine Learning Repository.

Original dataset:
- Rows: 541,909
- Columns: 8

Place the Excel file locally at:

`data/online+retail/Online Retail.xlsx`

**Important:** The original dataset is not included in this GitHub repository.

## Project Structure

```text
Intelligent-Product-Recommendation-system/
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

The dataset is stored locally in the `data/` directory and excluded from GitHub.

## Requirements

- Python
- Pandas
- OpenPyXL

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

From the project root directory:

```bash
python main.py
```

## Current Progress

### Data Inspection and Preprocessing

- [x] Load the Excel dataset
- [x] Inspect dataset shape and columns
- [x] Inspect data types
- [x] Analyze missing values
- [x] Remove rows with missing CustomerID
- [x] Detect and remove duplicate rows
- [x] Inspect invalid Quantity values
- [x] Inspect invalid UnitPrice values
- [x] Identify cancelled transactions
- [x] Remove cancelled transactions
- [x] Filter invalid quantity and unit-price values
- [x] Inspect transaction dates
- [x] Calculate TotalPrice for each transaction
- [x] Calculate total spending for each customer

### Recommendation System Development

- [ ] Create customer-product matrix
- [ ] Calculate customer similarities
- [ ] Develop product recommendation algorithm
- [ ] Generate product recommendations
- [ ] Evaluate recommendation performance

## Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Machine Learning

## Important Note

This project is under active development. The recommendation algorithm and evaluation components will be implemented in upcoming development stages.

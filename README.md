# Online Retail Data Analysis

## Project Overview
This project uses Python and Pandas to inspect and perform initial cleaning on an online retail transactions dataset.

The work completed so far includes dataset inspection, missing-value analysis, duplicate detection and removal, inspection of unusual quantity and unit-price values, cancelled-invoice identification, and transaction-date inspection.

## Dataset
The original dataset has 541,909 rows and 8 columns.

Place the Excel file at:

`data/online+retail/Online Retail.xlsx`

The dataset is not included in this repository. Add it locally before running the project.

## Project Structure

```text
online_retail_github_project/
├── data/
│   └── online+retail/
├── models/
├── src/
│   ├── __init__.py
│   └── data_inspection.py
├── tests/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements
- Python
- pandas
- openpyxl

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

From the project root:

```bash
python main.py
```

Or run the inspection module directly:

```bash
python src/data_inspection.py
```

## Current Progress
- [x] Load the Excel dataset
- [x] Inspect dataset shape and columns
- [x] Inspect data types
- [x] Count missing values and calculate percentages
- [x] Remove rows with missing `CustomerID`
- [x] Detect and remove duplicate rows
- [x] Inspect `Quantity <= 0`
- [x] Inspect `UnitPrice <= 0`
- [x] Identify cancelled invoices
- [x] Inspect the first and last transaction dates
- [ ] Continue data cleaning and exploratory data analysis

## Important Note
At this stage, rows with non-positive `Quantity` or `UnitPrice` are inspected but not removed. Their treatment will be decided in a later analysis step.

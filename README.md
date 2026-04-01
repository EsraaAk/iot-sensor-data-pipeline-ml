# IoT Sensor Data Pipeline & ML Classification

A hands-on ETL and machine learning practice project. Covers Python fundamentals through to a complete data engineering pipeline — cleaning raw IoT sensor readings, performing exploratory data analysis, engineering features, and training baseline classification models.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | All scripts |
| pandas | Data loading, cleaning, transformation |
| matplotlib | Exploratory data analysis plots |
| scikit-learn | ML feature engineering and classification models |
| JSON / CSV | Raw and processed data formats |

---

## Project Structure

```
├── python-basics/
│   ├── hello-world-warmup.py        # First print/arithmetic exercises
│   ├── bmi-calculator-input.py      # User input, type conversion, BMI formula
│   └── variables-and-types.py       # Variables, strings, floats, booleans
│
├── conditionals/
│   ├── age-checker.py               # if/else: adult vs minor
│   ├── weather-clothing-advisor.py  # Temperature-based clothing recommendations
│   └── gym-access-checker.py        # Eligibility check with AND/OR conditions
│
├── loops/
│   ├── countdown-timer.py           # while loop countdown
│   ├── number-accumulator.py        # Accumulate user input until 0
│   ├── name-length-filter.py        # Filter list by string length
│   ├── multiples-of-three.py        # for loop with modulo filtering
│   ├── password-loop.py             # Loop until correct password entered
│   ├── grade-calculator.py          # Function: numeric grade to letter grade
│   └── outfit-recommender.py        # Function with nested conditionals + loop
│
├── data-structures/
│   ├── favorite-foods-list.py       # Build list from user input
│   ├── list-operations-demo.py      # append, remove, pop in sequence
│   ├── list-average.py              # Average of a list with sum/len
│   ├── animal-search.py             # Linear search in list of dicts
│   ├── car-list-manager.py          # Add/remove dict entries in a list
│   ├── car-filter-by-year.py        # Filter list by dict value
│   ├── colour-length-filter.py      # Filter by string length
│   ├── price-filter.py              # Filter products above price threshold
│   └── student-grade-filter.py      # Filter students by grade value
│
├── shopping-cart-app/
│   └── shopping-cart.py             # Full CRUD system: add, remove, update price/qty, subtotal
│
└── etl-ml-pipeline/
    ├── raw_data.json                 # Raw IoT sensor readings (60+ records, messy)
    ├── etl-pipeline.py              # Extract → clean → validate → export
    ├── clean_data.csv               # Validated output of ETL pipeline
    ├── bad_rows.json                # Rejected records with rejection reasons
    ├── exploratory-data-analysis.py # Stats + 7 matplotlib visualizations
    ├── ml-feature-engineering.py    # One-hot encoding, time features, train/test split
    ├── ml_ready.csv                 # ML-ready feature matrix
    └── baseline-ml-models.py       # Random Forest + Logistic Regression classifiers
```

---

## ETL & ML Pipeline — How It Works

### 1. Raw Data
`raw_data.json` — 60+ IoT sensor readings from lab devices with intentional data quality issues:
- Inconsistent field names (`temp` vs `temp_c`, `humidity` vs `humidity_pct`)
- Missing and null values, type mismatches
- Out-of-range readings (e.g. 200°C, humidity > 100%)
- Duplicate records, inconsistent timestamp formats

### 2. ETL Pipeline
```bash
python etl-ml-pipeline/etl-pipeline.py
```
Cleans, validates, and standardizes all records. Outputs:
- `clean_data.csv` — validated, normalized readings
- `bad_rows.json` — rejected records with rejection reason

### 3. Exploratory Data Analysis
```bash
python etl-ml-pipeline/exploratory-data-analysis.py
```
Generates 7 plots: temperature/humidity distributions, per-site breakdowns, status counts, readings per site, and a temperature vs humidity correlation chart.

### 4. Feature Engineering
```bash
python etl-ml-pipeline/ml-feature-engineering.py
```
Extracts time features (hour, weekday), one-hot encodes categorical variables, handles missing values, performs a time-based train/test split. Outputs `ml_ready.csv`.

### 5. Baseline Models
```bash
python etl-ml-pipeline/baseline-ml-models.py
```
Trains and evaluates two classifiers on the `status` target column:
- **Random Forest** (200 estimators, class-weight balanced)
- **Logistic Regression** (max_iter=2000)

Reports accuracy, confusion matrix, classification report, and feature importances.

---

## Getting Started

### Prerequisites
- Python 3.8+
- Install dependencies:

```bash
pip install pandas matplotlib scikit-learn
```

### Run the full pipeline
```bash
python etl-ml-pipeline/etl-pipeline.py
python etl-ml-pipeline/exploratory-data-analysis.py
python etl-ml-pipeline/ml-feature-engineering.py
python etl-ml-pipeline/baseline-ml-models.py
```

### Run individual practice scripts
Each script in `python-basics/`, `conditionals/`, `loops/`, `data-structures/`, and `shopping-cart-app/` is self-contained:
```bash
python python-basics/bmi-calculator-input.py
```

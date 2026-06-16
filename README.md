# California Housing Price Prediction

## Project Overview

This project predicts California housing prices using Machine Learning.

The project covers the complete Data Science workflow:

* Exploratory Data Analysis (EDA)
* Data Cleaning & Preprocessing
* Feature Engineering
* Model Training
* Model Evaluation
* Model Comparison
* Streamlit Web Application

---

## Dataset

The dataset contains housing information from California districts.

### Features

| Feature            | Description                              |
| ------------------ | ---------------------------------------- |
| longitude          | Longitude of the district                |
| latitude           | Latitude of the district                 |
| housing_median_age | Median age of houses                     |
| total_rooms        | Total number of rooms in the district    |
| total_bedrooms     | Total number of bedrooms in the district |
| population         | Total population of the district         |
| households         | Number of households in the district     |
| median_income      | Median household income                  |
| ocean_proximity    | Distance from the ocean                  |
| median_house_value | Target variable                          |

---

## Project Structure

```text
california_housing_prices/

├── app/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   ├── checkpoints/
│   └── trained/
│       └── random_forest_model.pkl
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_model_baseline.ipynb
│   └── 04_model_comparison.ipynb
│
├── reports/
│   └── final_report.md
│
├── requirements.txt
└── README.md
```

---

## Exploratory Data Analysis

Performed:

* Missing value analysis
* Distribution analysis
* Correlation analysis
* Geographic visualization
* Feature relationship analysis

---

## Data Cleaning

Performed:

* Missing value imputation
* One-hot encoding
* Feature and target separation
* Train-test split

---

## Models Used

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor

---

## Model Performance

### Best Model: Random Forest

| Metric   | Score  |
| -------- | ------ |
| MAE      | 31,639 |
| RMSE     | 49,038 |
| R² Score | 0.8165 |

The Random Forest model achieved the highest predictive performance and was selected as the final model.

---

## Streamlit Application

Run the application:

```bash
streamlit run app/app.py
```

Open:

```text
http://localhost:8501
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* Joblib
* Streamlit

---

## Future Improvements

* Hyperparameter tuning
* XGBoost implementation
* Model deployment to cloud
* Docker support
* CI/CD pipeline

---

## Author

Data Science & MLOps Portfolio Project

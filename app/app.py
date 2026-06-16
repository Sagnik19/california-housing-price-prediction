import streamlit as st
import pandas as pd
import joblib

# Load model
from pathlib import Path
import joblib

BASE_DIR = Path(r"E:\Project\california_housing_prices")
MODEL_PATH = BASE_DIR / "models" / "trained" / "random_forest_model.pkl"

model = joblib.load(MODEL_PATH)

print(type(model))

# Title
st.title("🏠 California Housing Price Prediction")

st.markdown("Enter housing details and click Predict.")

with st.expander("📖 What do these fields mean?"):

    st.markdown("""
    | Feature | Meaning |
    |----------|----------|
    | Total Rooms | Total number of rooms in all houses in that district |
    | Total Bedrooms | Total number of bedrooms in all houses in that district |
    | Population | Number of people living in that district |
    | Households | Number of households (families/homes) in that district |
    | Median Income | Median household income in the district (in tens of thousands of USD) |

    **Example**

    Median Income = 8.3252

    Actual Income = 8.3252 × $10,000

    Actual Income ≈ $83,252/year
    """)

# User Inputs
longitude = st.number_input("Longitude", value=-122.23)
latitude = st.number_input("Latitude", value=37.88)

housing_median_age = st.number_input(
    "Housing Median Age",
    min_value=1,
    max_value=100,
    value=41
)

total_rooms = st.number_input(
    "Total Rooms",
    min_value=1,
    value=880
)

total_bedrooms = st.number_input(
    "Total Bedrooms",
    min_value=1,
    value=129
)

population = st.number_input(
    "Population",
    min_value=1,
    value=322
)

households = st.number_input(
    "Households",
    min_value=1,
    value=126
)

median_income = st.number_input(
    "Median Income",
    min_value=0.0,
    value=8.3252
)

ocean_proximity = st.selectbox(
    "Ocean Proximity",
    [
        "<1H OCEAN",
        "INLAND",
        "NEAR BAY",
        "NEAR OCEAN",
        "ISLAND"
    ]
)

# Create Input Data
input_data = pd.DataFrame({
    "longitude": [longitude],
    "latitude": [latitude],
    "housing_median_age": [housing_median_age],
    "total_rooms": [total_rooms],
    "total_bedrooms": [total_bedrooms],
    "population": [population],
    "households": [households],
    "median_income": [median_income]
})

# One Hot Encoding
input_data["ocean_proximity_INLAND"] = 0
input_data["ocean_proximity_ISLAND"] = 0
input_data["ocean_proximity_NEAR BAY"] = 0
input_data["ocean_proximity_NEAR OCEAN"] = 0

if ocean_proximity == "INLAND":
    input_data["ocean_proximity_INLAND"] = 1

elif ocean_proximity == "ISLAND":
    input_data["ocean_proximity_ISLAND"] = 1

elif ocean_proximity == "NEAR BAY":
    input_data["ocean_proximity_NEAR BAY"] = 1

elif ocean_proximity == "NEAR OCEAN":
    input_data["ocean_proximity_NEAR OCEAN"] = 1

# Prediction
if st.button("Predict House Price"):

    prediction = model.predict(input_data)

    st.success(
        f"Predicted House Value: ${prediction[0]:,.2f}"
    )
import joblib
import pandas as pd


MODEL_PATH = "../models/trained/random_forest_model.pkl"


def load_model():
    return joblib.load(MODEL_PATH)


def predict_house_price(model, data):

    input_df = pd.DataFrame([data])

    prediction = model.predict(input_df)

    return prediction[0]
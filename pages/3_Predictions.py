
# pages/3_Predictions.py

import streamlit as st
import joblib
import numpy as np

st.set_page_config(
    page_title="Predictions",
    layout="wide"
)

st.title("🤖 Customer Segment Prediction")

MODEL_PATH = "models/kmeans_model.pkl"
SCALER_PATH = "models/scaler.pkl"

try:

    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)

    st.success("Model Loaded Successfully")

except Exception:

    st.error(
        "Train and save model first from Segmentation page."
    )

    st.stop()

# ------------------------------
# User Inputs
# ------------------------------

col1, col2, col3 = st.columns(3)

with col1:

    age = st.number_input(
        "Age",
        min_value=10,
        max_value=100,
        value=30
    )

with col2:

    income = st.number_input(
        "Annual Income",
        min_value=0,
        value=50000
    )

with col3:

    spending = st.number_input(
        "Spending Score",
        min_value=0,
        max_value=100,
        value=50
    )

# ------------------------------
# Prediction
# ------------------------------

if st.button("Predict Segment"):

    customer = np.array(
        [[age, income, spending]]
    )

    scaled = scaler.transform(
        customer
    )

    cluster = model.predict(
        scaled
    )[0]

    cluster_names = {

        0: "Premium Customer",
        1: "Budget Customer",
        2: "Regular Customer",
        3: "High Value Customer",
        4: "Loyal Customer"

    }

    segment = cluster_names.get(
        cluster,
        f"Cluster {cluster}"
    )

    st.success(
        f"Predicted Segment: {segment}"
    )

    st.metric(
        "Cluster",
        cluster
    )

    if segment == "Premium Customer":

        st.info(
            "Offer exclusive rewards and VIP membership."
        )

    elif segment == "Budget Customer":

        st.info(
            "Offer discounts and promotional campaigns."
        )

    else:

        st.info(
            "Target with personalized marketing."
        )
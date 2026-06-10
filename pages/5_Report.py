# pages/5_Report.py

import streamlit as st
import pandas as pd

from modules.preprocessing import DataPreprocessor
from modules.clustering import CustomerClustering
from modules.insights import BusinessInsights

st.set_page_config(
    page_title="Reports",
    layout="wide"
)

st.title("📄 Customer Analytics Reports")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(
        uploaded_file
    )

    preprocessor = DataPreprocessor()

    df = preprocessor.clean_data(
        df
    )

    features = (
        preprocessor.feature_selection(df)
    )

    scaled = (
        preprocessor.fit_transform(
            features
        )
    )

    model = CustomerClustering(
        n_clusters=5
    )

    labels = model.train(
        scaled
    )

    df["Cluster"] = labels

    summary = (
        BusinessInsights
        .generate_cluster_summary(
            df
        )
    )

    st.subheader(
        "Cluster Analysis Report"
    )

    st.dataframe(summary)

    st.markdown("---")

    # -----------------------------
    # Download Segmented Dataset
    # -----------------------------

    csv_data = (
        df.to_csv(index=False)
        .encode("utf-8")
    )

    st.download_button(
        label="⬇ Download Segmented Dataset",
        data=csv_data,
        file_name="segmented_customers.csv",
        mime="text/csv"
    )

    # -----------------------------
    # Download Summary
    # -----------------------------

    summary_csv = (
        summary.to_csv()
        .encode("utf-8")
    )

    st.download_button(
        label="⬇ Download Cluster Summary",
        data=summary_csv,
        file_name="cluster_summary.csv",
        mime="text/csv"
    )

    st.markdown("---")

    st.subheader(
        "Executive Summary"
    )

    st.write(
        f"Total Customers: {len(df)}"
    )

    st.write(
        f"Total Segments: {len(summary)}"
    )

    highest_income = (
        summary["income"]
        .idxmax()
    )

    highest_spending = (
        summary["tenure"]
        .idxmax()
    )

    st.success(
        f"Highest Income Segment: Cluster {highest_income}"
    )

    st.success(
        f"Highest Spending Segment: Cluster {highest_spending}"
    )

else:

    st.info(
        "Upload a dataset to generate reports."
    )
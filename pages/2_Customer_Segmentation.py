# pages/2_Customer_Segmentation.py

import streamlit as st
import pandas as pd

from modules.preprocessing import DataPreprocessor
from modules.clustering import CustomerClustering
from modules.visualization import CustomerVisualizer


st.set_page_config(
    page_title="Segmentation",
    layout="wide"
)

st.title(
    "🎯 Customer Segmentation"
)

uploaded_file = st.file_uploader(
    "Upload Customer Dataset",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    preprocessor = DataPreprocessor()

    df = preprocessor.clean_data(
        df
    )

    features = (
        preprocessor
        .feature_selection(df)
    )

    scaled_data = (
        preprocessor
        .fit_transform(features)
    )

    st.subheader(
        "Choose Number of Clusters"
    )

    cluster_count = st.slider(
        "Clusters",
        min_value=2,
        max_value=10,
        value=5
    )

    # ----------------------------------
    # Train KMeans
    # ----------------------------------

    cluster_model = (
        CustomerClustering(
            n_clusters=cluster_count
        )
    )

    labels = (
        cluster_model.train(
            scaled_data
        )
    )

    df["Cluster"] = labels

    silhouette = (
        cluster_model
        .calculate_silhouette(
            scaled_data,
            labels
        )
    )

    st.success(
        f"Silhouette Score: {silhouette}"
    )

    st.markdown("---")

    # ----------------------------------
    # Cluster Distribution
    # ----------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.plotly_chart(
            CustomerVisualizer
            .cluster_pie_chart(df),
            use_container_width=True
        )

    with col2:

        st.plotly_chart(
            CustomerVisualizer
            .cluster_bar_chart(df),
            use_container_width=True
        )

    st.markdown("---")

    # ----------------------------------
    # Scatter Plot
    # ----------------------------------

    st.subheader(
        "Customer Segmentation Plot"
    )

    st.plotly_chart(
        CustomerVisualizer
        .cluster_scatter(df),
        use_container_width=True
    )

    st.markdown("---")

    # ----------------------------------
    # Age vs Spending
    # ----------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.plotly_chart(
            CustomerVisualizer
            .age_vs_spending(df),
            use_container_width=True
        )

    with col2:

        st.plotly_chart(
            CustomerVisualizer
            .income_vs_age(df),
            use_container_width=True
        )

    st.markdown("---")

    # ----------------------------------
    # Cluster Table
    # ----------------------------------

    st.subheader(
        "Segmented Customers"
    )

    st.dataframe(df)

    # ----------------------------------
    # Save Model Button
    # ----------------------------------

    if st.button(
        "Save Model"
    ):

        cluster_model.save_model(
            "models/kmeans_model.pkl"
        )

        preprocessor.save_scaler(
            "models/scaler.pkl"
        )

        st.success(
            "Model Saved Successfully"
        )

else:

    st.info(
        "Upload a CSV file."
    )
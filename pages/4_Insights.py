import streamlit as st
import pandas as pd

from modules.preprocessing import DataPreprocessor
from modules.clustering import CustomerClustering

from modules.insights import BusinessInsights

st.set_page_config(
    page_title="Insights",
    layout="wide"
)

st.title("📈 Customer Business Insights")

uploaded_file = st.file_uploader(
    "Upload Customer Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    try:

        df = pd.read_csv(
    uploaded_file,
    sep=None,
    engine="python"
)  
        st.write("Columns Found:")
        st.write(df.columns.tolist())

        st.write("Sample Data:")
        st.dataframe(df.head())
        st.write("Columns Found:")
        st.write(df.columns.tolist())
        st.success(
            "Dataset Loaded Successfully"
        )

        preprocessor = DataPreprocessor()

        df = preprocessor.clean_data(df)

        features = (
            preprocessor.feature_selection(df)
        )

        scaled_data = (
            preprocessor.fit_transform(features)
        )

        cluster_model = CustomerClustering(
            n_clusters=5
        )

        labels = cluster_model.train(
            scaled_data
        )

        df["Cluster"] = labels

        st.subheader(
            "Clustered Dataset Preview"
        )

        st.dataframe(
            df.head()
        )

        summary = (
            BusinessInsights
            .generate_cluster_summary(df)
        )

        st.subheader(
            "Cluster Summary"
        )

        st.dataframe(summary)

        cluster_names = (
            BusinessInsights
            .assign_cluster_names(
                summary
            )
        )

        st.subheader(
            "Customer Segments"
        )

        for cluster, name in cluster_names.items():

            st.success(
                f"Cluster {cluster}: {name}"
            )

        recommendations = (
            BusinessInsights
            .generate_recommendations(
                summary
            )
        )

        st.subheader(
            "Marketing Recommendations"
        )

        for rec in recommendations:

            st.info(rec)

    except Exception as e:

        st.error(
            f"Error: {e}"
        )

else:

    st.info(
        "Please upload a customer dataset."
    )
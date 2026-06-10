# pages/1_Dashboard.py

import streamlit as st
import pandas as pd

from modules.data_loader import DataLoader
from modules.visualization import CustomerVisualizer


st.set_page_config(
    page_title="Dashboard",
    layout="wide"
)

st.title("📊 Customer Analytics Dashboard")

uploaded_file = st.file_uploader(
    "Upload Customer Dataset",
    type=["csv"]
)

if uploaded_file:

    pd.read_csv(
    uploaded_file,
    sep=None,
    engine="python"
)

    st.success("Dataset Loaded Successfully")

    st.subheader("Dataset Preview")

    if uploaded_file is not None:

      st.write("File Name:", uploaded_file.name)
      st.write("File Size:", uploaded_file.size)

      uploaded_file.seek(0)

      df = pd.read_csv(uploaded_file)

      st.dataframe(df.head())
    # -------------------------------
    # KPI SECTION
    # -------------------------------

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Total Customers",
            len(df)
        )

    with col2:

        st.metric(
            "Average Age",
            round(
                df["Age"].mean(),
                2
            )
        )

    with col3:

        st.metric(
    "Average Income",
    round(
        df["income"].mean(),
        2
    )
)

    with col4:

        st.metric(
            "Average Spending",
            round(
                df["tenure"].mean(),
                2
            )
        )

    st.markdown("---")

    # -------------------------------
    # DISTRIBUTION CHARTS
    # -------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.plotly_chart(
            CustomerVisualizer
            .income_distribution(df),
            use_container_width=True
        )

    with col2:

        st.plotly_chart(
            CustomerVisualizer
            .spending_distribution(df),
            use_container_width=True
        )

    st.markdown("---")

    # -------------------------------
    # HEATMAP
    # -------------------------------

    st.subheader(
        "Correlation Heatmap"
    )

    st.pyplot(
        CustomerVisualizer
        .heatmap(df)
    )

else:

    st.info(
        "Upload a CSV file to begin."
    )
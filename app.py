# app.py

import streamlit as st
import pandas as pd
import os

# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="AI Customer Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# Load CSS
# --------------------------------------------------

css_file = "assets/style.css"

if os.path.exists(css_file):

    with open(css_file) as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# --------------------------------------------------
# Header
# --------------------------------------------------

st.markdown(
    """
    <div class='main-header'>
        <h1>📊 AI-Driven Customer Analytics Platform</h1>
        <p>Customer Segmentation, Insights & Predictions</p>
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.title("Navigation")

    st.success(
        "Select a page from the sidebar."
    )

    st.markdown("---")

    st.subheader("Project Features")

    st.write("✅ Customer Segmentation")
    st.write("✅ K-Means Clustering")
    st.write("✅ Business Insights")
    st.write("✅ Customer Predictions")
    st.write("✅ Report Generation")

    st.markdown("---")

    st.info(
        "Developed using Streamlit + Scikit-Learn"
    )

# --------------------------------------------------
# Welcome Page
# --------------------------------------------------

col1, col2 = st.columns([2, 1])

with col1:

    st.markdown(
        """
        ## Welcome

        This platform helps businesses understand
        customer behavior using Machine Learning.

        ### Features

        - Customer Segmentation
        - Cluster Analysis
        - Customer Insights
        - Predict New Customers
        - Download Reports

        Use the left sidebar to navigate.
        """
    )

with col2:

    st.metric(
        label="ML Algorithm",
        value="K-Means"
    )

    st.metric(
        label="Visualization",
        value="Plotly"
    )

    st.metric(
        label="Framework",
        value="Streamlit"
    )

st.markdown("---")

st.subheader("Project Workflow")

st.markdown(
    """
    Customer Data

    ↓

    Data Cleaning

    ↓

    Feature Scaling

    ↓

    K-Means Clustering

    ↓

    Customer Segmentation

    ↓

    Business Insights
    """
)

st.success(
    "Navigate to Dashboard page to start analysis."
)
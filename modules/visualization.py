# modules/visualization.py

import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt


class CustomerVisualizer:

    @staticmethod
    def cluster_scatter(df):

        fig = px.scatter(
            df,
            x="income",
            y="tenure",
            color="Cluster",
            size="Age",
            hover_data=[
                "customer_id",
                "name",
                "city",
                "gender"
            ],
            title="Customer Segmentation"
        )

        fig.update_layout(
            template="plotly_white"
        )

        return fig

    @staticmethod
    def income_distribution(df):

        fig = px.histogram(
            df,
            x="income",
            nbins=20,
            title="Income Distribution"
        )

        fig.update_layout(
            template="plotly_white"
        )

        return fig

    @staticmethod
    def spending_distribution(df):

        fig = px.histogram(
            df,
            x="tenure",
            nbins=20,
            title="Customer Tenure Distribution"
        )

        fig.update_layout(
            template="plotly_white"
        )

        return fig

    @staticmethod
    def cluster_pie_chart(df):

        cluster_counts = (
            df["Cluster"]
            .value_counts()
            .reset_index()
        )

        cluster_counts.columns = [
            "Cluster",
            "Count"
        ]

        fig = px.pie(
            cluster_counts,
            values="Count",
            names="Cluster",
            title="Customer Cluster Distribution"
        )

        return fig

    @staticmethod
    def age_vs_spending(df):

        fig = px.scatter(
            df,
            x="Age",
            y="tenure",
            color="Cluster",
            hover_name="name",
            title="Age vs Tenure"
        )

        return fig

    @staticmethod
    def income_vs_age(df):

        fig = px.scatter(
            df,
            x="Age",
            y="income",
            color="Cluster",
            hover_name="name",
            title="Age vs Income"
        )

        return fig

    @staticmethod
    def cluster_bar_chart(df):

        cluster_summary = (
            df.groupby("Cluster")
            .size()
            .reset_index(name="Customers")
        )

        fig = px.bar(
            cluster_summary,
            x="Cluster",
            y="Customers",
            title="Customers per Cluster"
        )

        return fig

    @staticmethod
    def heatmap(df):

        numerical_columns = [
            "Age",
            "income",
            "tenure"
        ]

        corr = (
            df[numerical_columns]
            .corr()
        )

        fig, ax = plt.subplots(
            figsize=(8, 5)
        )

        sns.heatmap(
            corr,
            annot=True,
            cmap="coolwarm",
            ax=ax
        )

        ax.set_title(
            "Customer Correlation Heatmap"
        )

        return fig
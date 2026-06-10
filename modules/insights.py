class BusinessInsights:

    @staticmethod
    def generate_cluster_summary(df):

        summary = (
            df.groupby("Cluster")
            .agg(
                {
                    "Age": "mean",
                    "income": "mean",
                    "tenure": "mean"
                }
            )
            .round(2)
        )

        return summary

    @staticmethod
    def assign_cluster_names(summary):

        cluster_names = {}

        for cluster in summary.index:

            income = summary.loc[cluster, "income"]
            tenure = summary.loc[cluster, "tenure"]

            if income > 100000:
                cluster_names[cluster] = "Premium Customers"

            elif income > 70000:
                cluster_names[cluster] = "High Income Customers"

            elif tenure > 10:
                cluster_names[cluster] = "Loyal Customers"

            elif income < 50000:
                cluster_names[cluster] = "Budget Customers"

            else:
                cluster_names[cluster] = "Regular Customers"

        return cluster_names

    @staticmethod
    def generate_recommendations(summary):

        recommendations = []

        for cluster in summary.index:

            income = summary.loc[cluster, "income"]
            tenure = summary.loc[cluster, "tenure"]

            if income > 100000:

                recommendations.append(
                    f"Cluster {cluster}: Offer VIP Membership and Premium Services."
                )

            elif income > 70000:

                recommendations.append(
                    f"Cluster {cluster}: Recommend Premium Product Campaigns."
                )

            elif tenure > 10:

                recommendations.append(
                    f"Cluster {cluster}: Reward Loyalty with Special Offers."
                )

            else:

                recommendations.append(
                    f"Cluster {cluster}: Target with Discount Promotions."
                )

        return recommendations
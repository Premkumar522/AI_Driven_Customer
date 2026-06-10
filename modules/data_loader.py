import pandas as pd


class DataLoader:

    REQUIRED_COLUMNS = [
    "customer_id",
    "name",
    "Age",
    "gender",
    "city",
    "income",
    "tenure",
    "segment"
]

    @staticmethod
    def load_csv(file_path):

        try:
            df = pd.read_csv(
    file_path,
    sep="\t"
)

            return df

        except Exception as e:

            raise Exception(
                f"Error loading dataset: {e}"
            )

    @staticmethod
    def validate_dataset(df):

        missing = []

        for column in DataLoader.REQUIRED_COLUMNS:

            if column not in df.columns:
                missing.append(column)

        if missing:

            raise ValueError(
                f"Missing columns: {missing}"
            )

        return True
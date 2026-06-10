import pandas as pd

from sklearn.preprocessing import StandardScaler

import joblib


class DataPreprocessor:

    def __init__(self):

        self.scaler = StandardScaler()

    def clean_data(self, df):

        df = df.copy()

        df.drop_duplicates(inplace=True)

        df.dropna(inplace=True)

        return df

    def feature_selection(self, df):

        features = df[
    [
        "Age",
        "income",
        "tenure"
    ]
]
        

        return features

    def fit_transform(self, features):

        scaled = self.scaler.fit_transform(
            features
        )

        return scaled

    def save_scaler(self, path):

        joblib.dump(
            self.scaler,
            path
        )

    @staticmethod
    def load_scaler(path):

        return joblib.load(path)
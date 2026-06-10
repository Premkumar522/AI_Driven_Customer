import joblib
import numpy as np


class CustomerPredictor:

    def __init__(
            self,
            model_path,
            scaler_path):

        self.model = joblib.load(
            model_path
        )

        self.scaler = joblib.load(
            scaler_path
        )

    def predict_customer(
            self,
            age,
            income,
            spending):

        customer = np.array(
            [
                [
                    age,
                    income,
                    spending
                ]
            ]
        )

        scaled = self.scaler.transform(
            customer
        )

        cluster = self.model.predict(
            scaled
        )[0]

        return cluster
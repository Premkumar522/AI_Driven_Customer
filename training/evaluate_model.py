from modules.data_loader import DataLoader

from modules.preprocessing import DataPreprocessor

from modules.clustering import CustomerClustering


DATA_PATH = "data/raw/customer_data.csv"

MODEL_PATH = "models/kmeans_model.pkl"


def evaluate():

    df = DataLoader.load_csv(
        DATA_PATH
    )

    preprocessor = DataPreprocessor()

    df = preprocessor.clean_data(
        df
    )

    features = (
        preprocessor.feature_selection(
            df
        )
    )

    scaled = (
        preprocessor.fit_transform(
            features
        )
    )

    model = (
        CustomerClustering.load_model(
            MODEL_PATH
        )
    )

    labels = model.predict(
        scaled
    )

    print(
        "Evaluation Complete"
    )

    print(
        f"Total Clusters: "
        f"{len(set(labels))}"
    )


if __name__ == "__main__":

    evaluate()
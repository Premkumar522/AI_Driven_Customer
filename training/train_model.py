from modules.data_loader import DataLoader

from modules.preprocessing import DataPreprocessor

from modules.clustering import CustomerClustering

from modules.utils import save_json


DATA_PATH = "data/raw/customer_data.csv"

MODEL_PATH = "models/kmeans_model.pkl"

SCALER_PATH = "models/scaler.pkl"

INFO_PATH = "models/cluster_info.json"


def train():

    print("Loading dataset...")

    df = DataLoader.load_csv(
        DATA_PATH
    )
    print("\nColumns Found:")
    print(df.columns.tolist())

    print("\nFirst 5 Rows:")
    print(df.head())
    DataLoader.validate_dataset(
        df
    )

    print("Cleaning data...")

    preprocessor = DataPreprocessor()

    df = preprocessor.clean_data(
        df
    )

    features = (
        preprocessor.feature_selection(
            df
        )
    )

    scaled_data = (
        preprocessor.fit_transform(
            features
        )
    )

    print("Training KMeans...")

    cluster_model = CustomerClustering(
        n_clusters=5
    )

    labels = cluster_model.train(
        scaled_data
    )

    silhouette = (
        cluster_model.calculate_silhouette(
            scaled_data,
            labels
        )
    )

    cluster_model.save_model(
        MODEL_PATH
    )

    preprocessor.save_scaler(
        SCALER_PATH
    )

    cluster_info = {

        "clusters": 5,

        "silhouette_score":
            silhouette,

        "total_customers":
            len(df)
    }

    save_json(
        cluster_info,
        INFO_PATH
    )

    print(
        f"Training completed.\n"
        f"Silhouette Score: {silhouette}"
    )


if __name__ == "__main__":

    train()
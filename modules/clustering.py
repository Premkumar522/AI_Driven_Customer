import joblib

from sklearn.cluster import KMeans

from sklearn.metrics import silhouette_score


class CustomerClustering:

    def __init__(self, n_clusters=5):

        self.n_clusters = n_clusters

        self.model = KMeans(
            n_clusters=n_clusters,
            random_state=42,
            n_init=10
        )

    def train(self, data):

        labels = self.model.fit_predict(
            data
        )

        return labels

    def predict(self, data):

        return self.model.predict(data)

    def save_model(self, path):

        joblib.dump(
            self.model,
            path
        )

    @staticmethod
    def load_model(path):

        return joblib.load(path)

    def calculate_silhouette(
            self,
            data,
            labels):

        score = silhouette_score(
            data,
            labels
        )

        return round(score, 4)

    @staticmethod
    def elbow_method(data):

        wcss = []

        for i in range(1, 11):

            kmeans = KMeans(
                n_clusters=i,
                random_state=42,
                n_init=10
            )

            kmeans.fit(data)

            wcss.append(
                kmeans.inertia_
            )

        return wcss
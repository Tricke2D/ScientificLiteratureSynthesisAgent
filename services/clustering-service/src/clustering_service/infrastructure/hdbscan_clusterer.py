import hdbscan
import numpy as np

MIN_CLUSTER_SIZE = 2
MIN_SAMPLES = 1

def run_clustering(embeddings: np.ndarray) -> np.ndarray:
    clusterer = hdbscan.HDBSCAN(
        min_cluster_size=MIN_CLUSTER_SIZE,
        min_samples=MIN_SAMPLES,
        metric='euclidean',
        cluster_selection_method='eom',
    )
    cluster_labels = clusterer.fit_predict(embeddings)
    return cluster_labels

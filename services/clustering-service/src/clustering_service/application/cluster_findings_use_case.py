from collections import defaultdict
from sqlalchemy.engine import Engine
from clustering_service.domain.finding_cluster import FindingCluster
from clustering_service.infrastructure.embedding_fetcher import fetch_findings_with_embedding
from clustering_service.infrastructure.hdbscan_clusterer import run_clustering
from clustering_service.infrastructure.cluster_repository import ClusterRepository

NOISE_LABEL = -1
MAX_SAMPLE_CLAIMS_PER_CLUSTER = 5

class ClusterFindingsUseCase:
    def __init__(self, engine: Engine, repository: ClusterRepository):
        self._engine = engine
        self._repository = repository

    def execute(self) -> list[FindingCluster]:
        finding_ids, claim_texts, embeddings = fetch_findings_with_embedding(self._engine)

        if len(finding_ids) < 2:
            print('Finding terlalu sedikit untuk clustering (minimal 2)')
            return []

        cluster_labels = run_clustering(embeddings)

        grouped: dict[int, FindingCluster] = defaultdict(lambda: FindingCluster(finding_ids=[]))
        for finding_id, claim_text, label in zip(finding_ids, claim_texts, cluster_labels):
            if label == NOISE_LABEL:
                continue

            cluster = grouped[label]
            cluster.finding_ids.append(finding_id)
            if len(cluster.sample_claims) < MAX_SAMPLE_CLAIMS_PER_CLUSTER:
                cluster.sample_claims.append(claim_text)

        clusters = list(grouped.values())
        noise_count = sum(1 for label in cluster_labels if label == NOISE_LABEL)
        print(f'Hasil clustering: {len(clusters)} cluster terbentuk, {noise_count} finding masuk noise')

        self._repository.save_many(clusters)
        return clusters
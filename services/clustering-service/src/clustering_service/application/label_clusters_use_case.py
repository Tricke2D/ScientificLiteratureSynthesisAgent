from sqlalchemy.engine import Engine
from clustering_service.infrastructure.cluster_repository import ClusterRepository
from clustering_service.infrastructure.cluster_topic_labeler import generate_topic_label
from clustering_service.infrastructure.embedding_fetcher import fetch_findings_with_embedding

MAX_SAMPLE_CLAIMS_FOR_LABELING = 5

class LabelClustersUseCase:
    def __init__(self, engine: Engine, repository: ClusterRepository):
        self._engine = engine
        self._repository = repository

    def execute(self) -> None:
        finding_ids, claim_texts, _ = fetch_findings_with_embedding(self._engine)
        claim_lookup = dict(zip(finding_ids, claim_texts))

        clusters = self._repository.fetch_all()
        print(f"Melabeli {len(clusters)} cluster...")

        for cluster_id, _current_label, finding_ids_in_cluster in clusters:
            sample_claims = [
                claim_lookup[fid] for fid in finding_ids_in_cluster[:MAX_SAMPLE_CLAIMS_FOR_LABELING]
                if fid in claim_lookup
            ]
            topic_label = generate_topic_label(sample_claims)
            self._repository.update_topic_label(cluster_id, topic_label)
            print(f"[OK] cluster_id={cluster_id}: '{topic_label}' ({len(finding_ids_in_cluster)} finding)")

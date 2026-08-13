from sqlalchemy import text
from sqlalchemy.engine import Engine
from clustering_service.domain.finding_cluster import FindingCluster

class ClusterRepository:
    def __init__(self, engine: Engine):
        self._engine = engine

    def save_many(self, clusters: list[FindingCluster]) -> None:
        with self._engine.begin() as conn:
            conn.execute(text('DELETE FROM finding_clusters'))
            insert_query = text("""
                INSERT INTO finding_clusters (topic_label, finding_ids)
                VALUES (:topic_label, :finding_ids)
            """)
            for cluster in clusters:
                conn.execute(insert_query, {
                    'topic_label': cluster.topic_label,
                    'finding_ids': cluster.finding_ids,
                })

    def fetch_all(self) -> list[tuple[int, str, list[int]]]:
        query = text('SELECT id, topic_label, finding_ids FROM finding_clusters')
        with self._engine.connect() as conn:
            return conn.execute(query).fetchall()

    def update_topic_label(self, cluster_id: int, topic_label: str) -> None:
        query = text('UPDATE finding_clusters SET topic_label = :topic_label WHERE id = :id')
        with self._engine.begin() as conn:
            conn.execute(query, {'topic_label': topic_label, 'id': cluster_id})
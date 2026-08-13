from sqlalchemy import text
from sqlalchemy.engine import Engine
from synthesis_service.infrastructure.contradiction_fetcher import fetch_contradictions_for_cluster
from synthesis_service.infrastructure.contradiction_summary_prompt_builder import (
    build_contradiction_summary_prompt, CONTRADICTION_SUMMARY_SYSTEM_PROMPT, NO_CONTRADICTION_TEXT
)
from synthesis_service.infrastructure.ollama_synthesis_client import call_ollama_text
from synthesis_service.infrastructure.synthesis_repository import SynthesisRepository


def _fetch_clusters(engine: Engine):
    query = text("SELECT id, topic_label, finding_ids FROM finding_clusters")
    with engine.connect() as conn:
        return conn.execute(query).fetchall()


class CompileContradictionSummaryUseCase:
    def __init__(self, engine: Engine, repository: SynthesisRepository):
        self._engine = engine
        self._repository = repository

    def execute(self) -> None:
        clusters = _fetch_clusters(self._engine)

        for cluster_id, topic_label, finding_ids in clusters:
            contradiction_rows = fetch_contradictions_for_cluster(self._engine, finding_ids)

            if not contradiction_rows:
                self._repository.update_contradiction_summary(topic_label, NO_CONTRADICTION_TEXT)
                print(f"'{topic_label}': tidak ada kontradiksi")
                continue

            prompt = build_contradiction_summary_prompt(topic_label, contradiction_rows)
            summary_text = call_ollama_text(CONTRADICTION_SUMMARY_SYSTEM_PROMPT, prompt).strip()
            self._repository.update_contradiction_summary(topic_label, summary_text)
            print(f"'{topic_label}': {len(contradiction_rows)} kontradiksi dikompilasi")

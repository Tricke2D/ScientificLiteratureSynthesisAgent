from sqlalchemy import text
from sqlalchemy.engine import Engine
from synthesis_service.infrastructure.consensus_prompt_builder import (
    build_consensus_prompt, CONSENSUS_SYSTEM_PROMPT
)
from synthesis_service.infrastructure.ollama_synthesis_client import call_ollama_json
from synthesis_service.infrastructure.consensus_response_parser import (
    parse_consensus_response, ConsensusParseError
)
from synthesis_service.infrastructure.synthesis_repository import SynthesisRepository

MAX_RETRY_ATTEMPTS = 3


def _fetch_clusters(engine: Engine):
    query = text("SELECT id, topic_label, finding_ids FROM finding_clusters")
    with engine.connect() as conn:
        return conn.execute(query).fetchall()


def _fetch_findings_lookup(engine: Engine) -> dict[int, dict]:
    query = text("""
        SELECT id, claim_text, methodology_summary, sample_size, region, limitation_text
        FROM extracted_findings
    """)
    with engine.connect() as conn:
        rows = conn.execute(query).fetchall()
    return {
        row[0]: {
            "id": row[0],
            "claim_text": row[1],
            "methodology_summary": row[2],
            "sample_size": row[3],
            "region": row[4],
            "limitation_text": row[5],
        }
        for row in rows
    }


class GenerateConsensusUseCase:
    def __init__(self, engine: Engine, repository: SynthesisRepository):
        self._engine = engine
        self._repository = repository

    def execute(self) -> None:
        clusters = _fetch_clusters(self._engine)
        findings_lookup = _fetch_findings_lookup(self._engine)

        for cluster_id, topic_label, finding_ids in clusters:
            findings = [findings_lookup[fid] for fid in finding_ids if fid in findings_lookup]
            if not findings:
                continue

            print(f"Menyusun consensus untuk '{topic_label}'...")
            prompt = build_consensus_prompt(topic_label, findings)
            result = self._generate_with_retry(prompt)

            if result:
                self._repository.upsert_consensus_and_gap(
                    topic_label, result["consensus_summary"], result["gap_identified"]
                )
                print(f"  [OK] tersimpan untuk '{topic_label}'")

    def _generate_with_retry(self, prompt: str) -> dict | None:
        for attempt in range(1, MAX_RETRY_ATTEMPTS + 1):
            try:
                raw_response = call_ollama_json(CONSENSUS_SYSTEM_PROMPT, prompt)
                return parse_consensus_response(raw_response)
            except ConsensusParseError as error:
                print(f"  [RETRY {attempt}/{MAX_RETRY_ATTEMPTS}] {error}")
        print(f"  [FAILED] gagal setelah {MAX_RETRY_ATTEMPTS} percobaan")
        return None

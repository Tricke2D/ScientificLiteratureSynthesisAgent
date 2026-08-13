from embedding_service.infrastructure.ollama_embedding_client import generate_embedding
from embedding_service.infrastructure.finding_vector_repository import FindingVectorRepository


class EmbedPendingFindingsUseCase:
    def __init__(self, repository: FindingVectorRepository):
        self._repository = repository

    def execute(self) -> int:
        pending = self._repository.fetch_findings_without_embedding()
        print(f"Finding yang perlu di-embed: {len(pending)}")

        for finding_id, claim_text in pending:
            embedding = generate_embedding(claim_text)
            self._repository.update_embedding(finding_id, embedding)
            print(f"[OK] finding_id={finding_id} ter-embed ({len(embedding)} dimensi)")

        return len(pending)

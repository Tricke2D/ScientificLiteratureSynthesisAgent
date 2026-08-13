import sys
import os
from sqlalchemy import create_engine
from embedding_service.application.embed_pending_findings_use_case import EmbedPendingFindingsUseCase
from embedding_service.infrastructure.finding_vector_repository import FindingVectorRepository
from embedding_service.infrastructure.ollama_embedding_client import generate_embedding

DATABASE_URL = "postgresql+psycopg://slsa_user:slsa_password@localhost:5432/slsa_db"


def main():
    engine = create_engine(DATABASE_URL)
    repository = FindingVectorRepository(engine)

    # Jalankan embedding
    embed_count = EmbedPendingFindingsUseCase(repository).execute()
    print(f"\n[OK] Total {embed_count} findings berhasil di-embed")

    # Demo similarity search
    if embed_count > 0:
        demo_query = "machine learning model performance"
        print(f"\n--- Demo similarity search untuk: '{demo_query}' ---")
        query_embedding = generate_embedding(demo_query)
        similar_findings = repository.find_similar_findings(query_embedding, top_k=5)

        for finding_id, claim_text, distance in similar_findings:
            print(f"[distance={distance:.4f}] id={finding_id}: {claim_text[:100]}...")


if __name__ == "__main__":
    main()

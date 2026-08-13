import sys
import os
from pathlib import Path
from sqlalchemy import create_engine, text

# Tambahkan path ke src extraction-service
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, "../../.."))
extraction_src = os.path.join(project_root, "services/extraction-service/src")
sys.path.insert(0, extraction_src)

from extraction_service.application.extract_findings_use_case import ExtractFindingsUseCase
from extraction_service.infrastructure.finding_repository import FindingRepository
from extraction_service.infrastructure.pdf_text_extractor import extract_pdf_text

DATABASE_URL = "postgresql+psycopg://slsa_user:slsa_password@localhost:5432/slsa_db"


def fetch_papers_without_findings(engine):
    query = text("""
        SELECT p.id, p.title, p.filename
        FROM papers p
        LEFT JOIN extracted_findings f ON f.paper_id = p.id
        WHERE f.id IS NULL
    """)
    with engine.connect() as conn:
        return conn.execute(query).fetchall()


def main():
    engine = create_engine(DATABASE_URL)
    use_case = ExtractFindingsUseCase(FindingRepository(engine))

    # Ambil semua paper yang belum diekstrak
    all_pending = fetch_papers_without_findings(engine)
    
    # FILTER: HANYA paper_id = 3
    pending_papers = [p for p in all_pending if p[0] == 3]
    
    print(f"Total paper yang perlu diekstrak: {len(all_pending)}")
    print(f"Paper yang akan diproses (ID=3): {len(pending_papers)}")

    for paper_id, title, filename in pending_papers:
        # Baca PDF dari file - path relatif dari folder extraction-service
        pdf_path = Path("../../data/raw_papers") / filename
        if not pdf_path.exists():
            print(f"[ERROR] File tidak ditemukan: {pdf_path.absolute()}")
            continue

        print(f"\n[PROCESSING] Paper {paper_id}: {title}")
        raw_text = extract_pdf_text(str(pdf_path))
        use_case.execute(paper_id, title, raw_text)


if __name__ == "__main__":
    main()
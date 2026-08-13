import argparse
import sys
import os
from pathlib import Path
from sqlalchemy import create_engine

# Tambahkan path ke src
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from ingestion_service.application.ingest_paper_use_case import IngestPaperUseCase
from ingestion_service.infrastructure.paper_repository import PaperRepository


def main():
    parser = argparse.ArgumentParser(description="Ingest folder PDF paper ke database")
    parser.add_argument("--input-dir", required=True, help="Folder berisi file PDF")
    args = parser.parse_args()

    DATABASE_URL = "postgresql+psycopg://slsa_user:slsa_password@localhost:5432/slsa_db"
    engine = create_engine(DATABASE_URL)
    use_case = IngestPaperUseCase(PaperRepository(engine))

    pdf_files = sorted(Path(args.input_dir).glob("*.pdf"))
    print(f"Ditemukan {len(pdf_files)} file PDF")

    for pdf_path in pdf_files:
        try:
            use_case.execute(str(pdf_path))
        except Exception as e:
            print(f"[ERROR] Gagal memproses {pdf_path.name}: {e}")

if __name__ == "__main__":
    main()
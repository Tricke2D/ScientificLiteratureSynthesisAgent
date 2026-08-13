import sys
import os
from pathlib import Path

# Tambahkan path ke src
current_file = os.path.abspath(__file__)
src_dir = os.path.abspath(os.path.join(os.path.dirname(current_file), '../..'))
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from sqlalchemy import create_engine
from contradiction_detection_service.application.detect_contradictions_use_case import DetectContradictionsUseCase
from contradiction_detection_service.infrastructure.contradiction_repository import ContradictionRepository

DATABASE_URL = 'postgresql+psycopg://slsa_user:slsa_password@localhost:5432/slsa_db'


def main():
    engine = create_engine(DATABASE_URL)
    repository = ContradictionRepository(engine)
    DetectContradictionsUseCase(engine, repository).execute()


if __name__ == "__main__":
    main()

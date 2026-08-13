import sys
import os
from pathlib import Path

# Tambahkan path ke src
current_file = os.path.abspath(__file__)
src_dir = os.path.abspath(os.path.join(os.path.dirname(current_file), '../..'))
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from sqlalchemy import create_engine
from synthesis_service.application.generate_consensus_use_case import GenerateConsensusUseCase
from synthesis_service.application.compile_contradiction_summary_use_case import CompileContradictionSummaryUseCase
from synthesis_service.application.generate_citation_report_use_case import GenerateCitationReportUseCase
from synthesis_service.infrastructure.synthesis_repository import SynthesisRepository

DATABASE_URL = 'postgresql+psycopg://slsa_user:slsa_password@localhost:5432/slsa_db'


def main():
    command = sys.argv[1] if len(sys.argv) > 1 else "consensus"
    engine = create_engine(DATABASE_URL)
    repository = SynthesisRepository(engine)

    if command == "consensus":
        GenerateConsensusUseCase(engine, repository).execute()
    elif command == "contradiction-summary":
        CompileContradictionSummaryUseCase(engine, repository).execute()
    elif command == "report":
        output_path = sys.argv[2] if len(sys.argv) > 2 else "output/reports/synthesis_report.md"
        GenerateCitationReportUseCase(engine).execute(output_path)
    else:
        print(f"Command tidak dikenal: {command}. Gunakan 'consensus', 'contradiction-summary', atau 'report'.")


if __name__ == "__main__":
    main()

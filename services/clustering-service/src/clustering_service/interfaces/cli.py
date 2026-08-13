import sys
import os
from pathlib import Path

# Tambahkan path ke src
current_file = os.path.abspath(__file__)
src_dir = os.path.abspath(os.path.join(os.path.dirname(current_file), '../..'))
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from sqlalchemy import create_engine
from clustering_service.application.cluster_findings_use_case import ClusterFindingsUseCase
from clustering_service.application.label_clusters_use_case import LabelClustersUseCase
from clustering_service.infrastructure.cluster_repository import ClusterRepository

DATABASE_URL = 'postgresql+psycopg://slsa_user:slsa_password@localhost:5432/slsa_db'

def main():
    # Ambil command dari argumen
    command = sys.argv[1] if len(sys.argv) > 1 else 'cluster'
    
    engine = create_engine(DATABASE_URL)
    repository = ClusterRepository(engine)

    if command == 'cluster':
        ClusterFindingsUseCase(engine, repository).execute()
    elif command == 'label':
        LabelClustersUseCase(engine, repository).execute()
    else:
        print(f"Command tidak dikenal: {command}. Gunakan 'cluster' atau 'label'.")

if __name__ == '__main__':
    main()
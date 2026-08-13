import sys
import os

# Tambahkan src ke Python path
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)

# Import dan jalankan
from clustering_service.interfaces.cli import main

if __name__ == '__main__':
    # Teruskan argumen command line
    main()
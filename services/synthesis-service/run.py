import sys
import os

# Tambahkan path ke src
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)

from synthesis_service.interfaces.cli import main

if __name__ == '__main__':
    main()
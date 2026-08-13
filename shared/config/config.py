import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql+psycopg://slsa_user:slsa_password@localhost:5432/slsa_db')
    OLLAMA_BASE_URL = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
    OLLAMA_MODEL = os.getenv('OLLAMA_MODEL', 'phi3:mini')
    OLLAMA_EMBEDDING_MODEL = os.getenv('OLLAMA_EMBEDDING_MODEL', 'nomic-embed-text')
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    MAX_TEXT_EXCERPT_CHARS = int(os.getenv('MAX_TEXT_EXCERPT_CHARS', '4000'))
    MAX_RETRY_ATTEMPTS = int(os.getenv('MAX_RETRY_ATTEMPTS', '3'))
    TIMEOUT_SECONDS = int(os.getenv('TIMEOUT_SECONDS', '300'))

config = Config()

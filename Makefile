up:
docker compose up -d

down:
docker compose down

logs:
docker compose logs -f

pull-models:
docker exec -it slsa-ollama ollama pull llama3.1:8b
docker exec -it slsa-ollama ollama pull nomic-embed-text

psql:
docker exec -it slsa-postgres psql -U slsa_user -d slsa_db

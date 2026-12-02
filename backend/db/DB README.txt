Run Dit in je CLI om de DB op te zetten in Podman

podman run -d \
  --name koelkast_checker_db \
  -e POSTGRES_USER=appuser \
  -e POSTGRES_PASSWORD=secret \
  -e POSTGRES_DB=appdb \
  -p 5433:5432 \
  -v pgdata:/var/lib/postgresql/data \
  docker.io/library/postgres:17

Maak een .env bestand aan in /backend (moet staan waar in de map waar pyproject.toml staat) en zet daar deze line in:
    DATABASE_URL=postgresql://appuser:secret@localhost:5433/appdb
Zet de .env in je gitignore
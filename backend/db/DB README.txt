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


Tables aanmaken

podman exec -it koelkast_checker_db psql -U appuser -d appdb -c \
"CREATE TABLE fridge (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    Quantity INT NOT NULL,
    expiry_date DATE NOT NULL
);"


Mockdata

podman exec -it koelkast_checker_db psql -U appuser -d appdb -c \
"INSERT INTO fridge (name, quantity, expiry_date) VALUES
    ('Ei', 6, '2026-12-26'),
    ('Melk', 2, '2027-01-20'),
    ('Kaas', 1, '2027-12-05');"
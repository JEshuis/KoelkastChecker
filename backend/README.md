## Lokaal opstarten (backend)

### 1. uv installeren (eenmalig)

macOS / Linux:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows (PowerShell):
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Open daarna een nieuwe terminal en controleer met `uv --version`.

### 2. Dependencies installeren

```bash
cd backend
uv sync
```

Dit maakt `.venv` aan en installeert exact de versies uit `uv.lock`.
Heb je de juiste Python-versie niet, dan downloadt uv die zelf.
Python en pip hoef je dus niet apart te installeren.

### 3. Backend starten

```bash
uv run fastapi dev app/main.py
```

Open http://127.0.0.1:8000/docs voor de API-documentatie.

### 4. Editor instellen

Kies `backend/.venv` als Python-interpreter
(VS Code: `Ctrl/Cmd+Shift+P` → *Python: Select Interpreter*).
Anders toont je editor importfouten, terwijl de code wel werkt.

## Afspraken

- Package toevoegen: `uv add <pakket>`, **niet** `pip install`.
  Alleen nodig tijdens ontwikkelen (bijv. pytest)? `uv add --dev <pakket>`
- Commit `pyproject.toml` en `uv.lock` altijd samen.
- Commit nooit `.venv/`.
- Na een pull met nieuwe dependencies: `uv sync`.
- De venv activeren is niet nodig: zet `uv run` voor je commando's (bijv. `uv run pytest`).
# Agri Advisor

Multi-agent FastAPI application for agriculture advisory with CSV-first offline capability and live API fallbacks.

## Setup

1. Create and activate a virtual environment
   - Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .venv\\Scripts\\Activate.ps1
     ```
   - macOS/Linux:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the server
   ```bash
   uvicorn agri_advisor.app:app --reload
   ```

4. Open the UI
   - Navigate to `http://localhost:8000`

## Project Structure

See the repository tree for directories like `agents`, `datasets`, `nlp`, `sample_csv`, `uploads`, `templates`, and `static`.

## CSV Uploads

- Upload CSVs from the homepage. Files are saved under `uploads/` as `{domain}.csv`.
- Supported domains: `weather`, `crop`, `market`, `finance`, `policy`.

## Live API Fallbacks

The agents first try local CSVs (uploads or samples) and then fall back to live APIs wrappred in `datasets/`. Provide API keys via environment variables when you implement the live calls:

- `OPENWEATHER_API_KEY`
- `AGMARKNET_API_KEY` (data.gov.in token)

## Localization

Basic translation is included using `googletrans`. Queries can be submitted in many languages; responses are returned in the input language.

## Development Notes

- Agents share a common base class in `agents/base_agent.py`.
- Intent detection is simple keyword-based in `nlp/intent_detector.py`.
- Offline canned responses live in `cache/offline_fallback.json`.



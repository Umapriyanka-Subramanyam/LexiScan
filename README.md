# LexiScan

LexiScan is an AI-powered legal contract analyzer that extracts key entities from contracts and agreements, including parties, dates, monetary amounts, locations, and organizations.

## Quick Start

1. Activate the virtual environment:
   ```powershell
   cd /d d:\LEXISCAN
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```
3. Run the backend:
   ```powershell
   python .\backend\app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.

## Project Structure

- `backend/` — Flask server and NLP extraction logic
- `frontend/` — static UI assets
- `requirements.txt` — Python dependencies

## Notes

The backend uses spaCy for named entity recognition, so the `en_core_web_sm` model must be installed before running the server.

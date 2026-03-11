@echo off
echo Starting StyleSense AI Backend (FastAPI)...
start cmd /k "uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload"

echo Starting StyleSense AI Frontend (Streamlit)...
timeout /t 3 /nobreak >nul
start cmd /k "streamlit run frontend/app.py"

echo Both services are starting up!

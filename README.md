AURA_EYE — FastAPI webcam WebSocket project

Quick start (macOS):

```bash
cd ~/Downloads/auraeye_project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m uvicorn app:app --reload --port 8000
# Open http://localhost:8000 and allow camera access
```

Notes:
- If `mediapipe` or `opencv-python-headless` fail to install on macOS (especially Apple Silicon), consider using a conda environment or a Docker image.
- For deployment on Render use the provided `Procfile` with the start command `gunicorn -k uvicorn.workers.UvicornWorker app:app`.

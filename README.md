# Streaming Website (Django + Next.js)

## Structure
- `backend/` Django REST API implementing matches, sports, stream, and image endpoints.
- `frontend/` Next.js app for browsing sports, matches, and opening stream embeds.

## Run backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver 8000
```

## Run frontend
```bash
cd frontend
npm install
NEXT_PUBLIC_API_BASE=http://localhost:8000/api npm run dev
```

## Pages
- `/` all matches
- `/sports` sport categories
- `/sports/[sport]` sport-specific matches
- `/match/[id]` stream player page

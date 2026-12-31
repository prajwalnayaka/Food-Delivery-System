@echo off
echo Starting Food Delivery System

start "FastAPI backend" cmd /k ".venv\Scripts\activate && uvicorn backend:app --reload --port 8000"

start "React Frontend" cmd /k "cd frontend && npm start"
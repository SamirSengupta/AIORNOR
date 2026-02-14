@echo off
echo Starting AI or Not App...

:: Start Backend
echo Starting Backend (Flask)...
start "AI or Not Backend" cmd /k "cd backend && python app.py"

:: Start Frontend
echo Starting Frontend (Vite)...
start "AI or Not Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo Application started!
echo Backend: http://localhost:5000
echo Frontend: http://localhost:5173
echo.
pause

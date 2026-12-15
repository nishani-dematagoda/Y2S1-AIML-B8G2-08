@echo off
REM ============================================================
REM  Stroke Risk App - trains/exports model, then starts
REM  the backend API + frontend server.
REM ============================================================
cd /d "%~dp0"

if not exist "results\best_stroke_model.pkl" (
    echo No exported model found. Training and exporting now...
    echo This reproduces the notebook and may take ~10-15 minutes.
    python train_export.py
    if errorlevel 1 (
        echo.
        echo Training failed. See the errors above.
        pause
        exit /b 1
    )
)

echo Starting backend API on http://127.0.0.1:8000 ...
start "StrokeRisk-Backend" cmd /k python backend_api.py

echo Starting frontend on http://127.0.0.1:5501 ...
start "StrokeRisk-Frontend" cmd /k python -m http.server 5501

timeout /t 4 >nul
echo.
echo Open http://127.0.0.1:5501 in your browser.
echo Close the two terminal windows to stop the app.

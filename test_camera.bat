@echo off
echo Testing Camera System...
echo.
echo Options:
echo 1. Run camera test
echo 2. Run camera diagnostics  
echo 3. Exit
echo.
set /p choice="Enter choice (1-3): "

if "%choice%"=="1" (
    python color_detection\recognizer.py
) else if "%choice%"=="2" (
    echo Press D when prompted for diagnostics...
    python color_detection\recognizer.py
) else (
    echo Exiting...
)

pause
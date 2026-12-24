@echo off
rem Double-click to open your year. Close the window to stop it.
cd /d "%~dp0"
py serve.py --open
pause

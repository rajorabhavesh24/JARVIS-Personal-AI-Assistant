
@echo off
title JARVIS - Personal AI Assistant

cd /d "%~dp0"

echo Starting JARVIS...
echo.

".venv-315\Scripts\python.exe" main.py

echo.
echo JARVIS has stopped.
pause

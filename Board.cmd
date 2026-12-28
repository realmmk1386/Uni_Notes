@echo off
cd /d "%~dp0"
python -B -X utf8 tools\board\server.py
if errorlevel 1 pause

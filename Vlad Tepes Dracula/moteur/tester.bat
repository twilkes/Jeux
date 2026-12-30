@echo off
rem Lance les tests automatiques du moteur (aucun fichier du jeu necessaire)
cd /d "%~dp0"
call "%~dp0outils\python.bat" || (pause & exit /b 1)
python -m pytest tests %*
if errorlevel 1 pause

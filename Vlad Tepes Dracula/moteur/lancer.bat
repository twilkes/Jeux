@echo off
rem Lance le moteur directement depuis l image CD (musique incluse)
rem Python : celui du PATH s il a pygame, sinon Anaconda (dossier VLAD_CONDA, par defaut G:\Anaconda3)
cd /d "%~dp0"
call "%~dp0outils\python.bat" || (pause & exit /b 1)
python -m vlad "..\jeu-00936-dracula_guerrier_carpates-pcwin\Dracula.bin" %*
if errorlevel 1 pause

@echo off
rem Prepare un Python qui a pygame : celui du PATH, sinon l Anaconda de VLAD_CONDA (par defaut G:\Anaconda3).
rem Appele par lancer.bat et tester.bat ; garde les reglages dans la fenetre appelante.
python -c "import pygame" >nul 2>nul && exit /b 0
if not defined VLAD_CONDA set "VLAD_CONDA=G:\Anaconda3"
if not exist "%VLAD_CONDA%\Scripts\activate.bat" (
  echo Python avec pygame introuvable. Installe pygame ou indique ton Anaconda : set VLAD_CONDA=C:\chemin\Anaconda3
  exit /b 1
)
call "%VLAD_CONDA%\Scripts\activate.bat" "%VLAD_CONDA%"
python -c "import pygame" >nul 2>nul || (echo pygame manque dans %VLAD_CONDA% : pip install pygame numpy & exit /b 1)
exit /b 0

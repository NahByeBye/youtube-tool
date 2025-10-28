@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul 2>&1
title YouTube Downloader - Launcher
color 0B

set "SCRIPT_DIR=%~dp0"
set "VENV_DIR=%SCRIPT_DIR%venv"
set "REQUIREMENTS=%SCRIPT_DIR%requirements.txt"
set "PYTHON_SCRIPT=%SCRIPT_DIR%youtube_downloader.py"
set "MIN_PYTHON_VERSION=3.7"

cls
echo.
echo ================================================================================
echo.
echo                        YOUTUBE DOWNLOADER - LAUNCHER
echo.
echo ================================================================================
echo.

echo [INFO] Verification de l'environnement...
echo.

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERREUR] Python n'est pas installe ou n'est pas dans le PATH
    echo.
    echo Solutions:
    echo   1. Installez Python depuis: https://www.python.org/downloads/
    echo   2. Assurez-vous de cocher "Add Python to PATH" lors de l'installation
    echo   3. Redemarrez votre ordinateur apres l'installation
    echo.
    goto :error_exit
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [OK] Python %PYTHON_VERSION% detecte
echo.

if not exist "%VENV_DIR%" (
    echo [INFO] Creation de l'environnement virtuel...
    python -m venv "%VENV_DIR%"
    
    if %errorlevel% neq 0 (
        echo [ERREUR] Echec de la creation de l'environnement virtuel
        echo.
        echo Solutions:
        echo   1. Verifiez que vous avez les droits d'ecriture dans ce dossier
        echo   2. Desactivez temporairement l'antivirus
        echo   3. Executez en tant qu'administrateur
        echo.
        goto :error_exit
    )
    
    echo [OK] Environnement virtuel cree avec succes
    echo.
) else (
    echo [OK] Environnement virtuel existant detecte
    echo.
)

echo [INFO] Activation de l'environnement virtuel...
call "%VENV_DIR%\Scripts\activate.bat"

if %errorlevel% neq 0 (
    echo [ERREUR] Echec de l'activation de l'environnement virtuel
    echo.
    echo Solutions:
    echo   1. Supprimez le dossier 'venv' et relancez ce script
    echo   2. Verifiez les permissions du dossier
    echo.
    goto :error_exit
)

echo [OK] Environnement virtuel active
echo.

echo [INFO] Verification des dependances...
pip show yt-dlp >nul 2>&1

if %errorlevel% neq 0 (
    echo [INFO] Installation des dependances requises...
    echo        Cela peut prendre quelques instants selon votre connexion...
    echo.
    
    python -m pip install --upgrade pip >nul 2>&1
    pip install -r "%REQUIREMENTS%" --no-cache-dir
    
    if %errorlevel% neq 0 (
        echo [ERREUR] Echec de l'installation des dependances
        echo.
        echo Solutions:
        echo   1. Verifiez votre connexion internet
        echo   2. Verifiez que le fichier requirements.txt existe
        echo   3. Essayez d'executer: pip install yt-dlp colorama
        echo.
        goto :error_exit
    )
    
    echo.
    echo [OK] Dependances installees avec succes
    echo.
) else (
    echo [OK] Dependances deja installees
    echo.
)

if not exist "%PYTHON_SCRIPT%" (
    echo [ERREUR] Le script principal est introuvable: %PYTHON_SCRIPT%
    echo.
    goto :error_exit
)

echo.
echo ================================================================================
echo.
echo                          LANCEMENT DU PROGRAMME
echo.
echo ================================================================================
echo.
echo.

python "%PYTHON_SCRIPT%"
set "EXIT_CODE=%errorlevel%"

call "%VENV_DIR%\Scripts\deactivate.bat" 2>nul

if %EXIT_CODE% neq 0 (
    echo.
    echo [AVERTISSEMENT] Le programme s'est termine avec le code d'erreur: %EXIT_CODE%
    echo.
)

echo.
echo ================================================================================
echo                            Programme termine
echo ================================================================================
echo.
pause
exit /b %EXIT_CODE%

:error_exit
echo.
echo [ERREUR FATALE] Impossible de continuer
echo.
pause
exit /b 1

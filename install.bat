@echo off
REM GIMP Plugin Installer for Windows
REM Copies batch_add_logo.py to GIMP 2.10 plug-ins folder

setlocal

set "GIMP_PLUGINS=%APPDATA%\GIMP\2.10\plug-ins"
set "SCRIPT_NAME=batch_add_logo.py"
set "SCRIPT_DIR=%~dp0"

echo ============================================
echo   GIMP Batch Add Logo Plugin Installer
echo ============================================
echo.

REM Check if GIMP plugins folder exists
if not exist "%GIMP_PLUGINS%" (
    echo Creating GIMP plug-ins folder...
    mkdir "%GIMP_PLUGINS%"
)

REM Check if script exists
if not exist "%SCRIPT_DIR%%SCRIPT_NAME%" (
    echo ERROR: %SCRIPT_NAME% not found in current directory!
    echo Please run this installer from the same folder as the script.
    pause
    exit /b 1
)

REM Copy the script
echo Copying %SCRIPT_NAME% to GIMP plug-ins folder...
copy /Y "%SCRIPT_DIR%%SCRIPT_NAME%" "%GIMP_PLUGINS%\%SCRIPT_NAME%"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ============================================
    echo   Installation successful!
    echo ============================================
    echo.
    echo Plugin installed to:
    echo   %GIMP_PLUGINS%\%SCRIPT_NAME%
    echo.
    echo Next steps:
    echo   1. Restart GIMP if it's running
    echo   2. Edit the configuration in the script:
    echo      - INPUT_FOLDER: folder with your images
    echo      - OUTPUT_FOLDER: folder for processed images
    echo      - LOGO_PATH: path to your logo file
    echo   3. In GIMP: Filters ^> Batch ^> Add Resized Logo to Images...
    echo.
) else (
    echo.
    echo ERROR: Failed to copy script. Please try running as Administrator.
)

pause

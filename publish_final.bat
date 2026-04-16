@echo off
REM Final GitHub Publisher - Simplified Version
REM For telemy77 - QuantitySurveyorAssistant

setlocal enabledelayedexpansion

title Quantity Surveyor Assistant - GitHub Publisher
color 0A

cls
echo.
echo ============================================================
echo  QUANTITY SURVEYOR ASSISTANT
echo  GitHub Publisher
echo ============================================================
echo.
echo Your Username: telemy77
echo Repository: QuantitySurveyorAssistant
echo.

REM Step 1: Create repository on GitHub
cls
echo Step 1: Creating Repository on GitHub...
echo.
echo Open this link in your browser:
echo https://github.com/new
echo.
echo And fill in:
echo   - Repository name: QuantitySurveyorAssistant
echo   - Description: AI-powered Quantity Surveyor Assistant with Groq API
echo   - Visibility: PUBLIC
echo   - DO NOT initialize with files (leave all unchecked)
echo.
echo Then click "Create repository"
echo.
pause
echo Repository created? Continuing...
echo.

REM Step 2: Configure Git
echo Step 2: Configuring Git...
cd C:\QuantitySurveyorAssistant

git config --global user.name "telemy77"
git config --global user.email "telemy77@github.com"

REM Step 3: Set remote and push
echo.
echo Step 3: Pushing code to GitHub...
echo.

REM Remove existing remote if it exists
git remote remove origin >nul 2>&1

REM Add remote
git remote add origin https://github.com/telemy77/QuantitySurveyorAssistant.git

REM Ensure main branch
git branch -M main >nul 2>&1

REM Push
echo Pushing to GitHub...
git push -u origin main

REM Check if successful
if errorlevel 0 (
    echo.
    echo ============================================================
    echo  SUCCESS!
    echo ============================================================
    echo.
    echo Your repository is now live at:
    echo https://github.com/telemy77/QuantitySurveyorAssistant
    echo.
    echo Files published:
    echo   - app.py (Main Streamlit application)
    echo   - requirements.txt (Dependencies)
    echo   - README.md (Documentation)
    echo   - .env.example (Configuration template)
    echo   - .gitignore (Security settings)
    echo   - Publishing helper scripts
    echo.
    echo Next steps:
    echo   1. Visit your repository
    echo   2. Add topics/tags for discoverability
    echo   3. Share the link with others
    echo   4. Future updates: git add . && git commit -m "Update" && git push
    echo.
) else (
    echo.
    echo ============================================================
    echo  NOTE
    echo ============================================================
    echo.
    echo If you see an authentication prompt, enter:
    echo   - Username: telemy77
    echo   - Password: Your GitHub personal access token
    echo     (Create at: https://github.com/settings/tokens)
    echo.
)

echo.
pause

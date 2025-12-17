@echo off
echo ========================================
echo ExCheck MVP - Deployment Script
echo ========================================
echo.

echo Step 1: Checking git status...
git status
echo.

echo Step 2: Please provide your GitHub username:
set /p GITHUB_USER="GitHub username: "

echo.
echo Step 3: Adding remote and pushing to GitHub...
git remote add origin https://github.com/%GITHUB_USER%/excheck-mvp.git 2>nul
git branch -M main
git push -u origin main

echo.
echo ========================================
echo If push was successful, go to:
echo https://vercel.com
echo And import your repository to deploy!
echo ========================================
pause


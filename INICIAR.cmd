@echo off
cd /d "%~dp0"
where node >nul 2>nul || (echo Instale Node.js 22+ & pause & exit /b 1)
if not exist node_modules (call npm install || (pause & exit /b 1))
call npm run build || (pause & exit /b 1)
echo Studio: http://localhost:3000
call npm start
pause

@echo off
title MarketGrid Commerce - Frontend & Proxy Server (Port 3000)
cd /d "%~dp0"
echo ========================================================
echo   MarketGrid Commerce - Multi-Tenant Portal & Proxy
echo   Starting Node.js Server on http://localhost:3000
echo ========================================================
echo.
node frontend/server.js
pause

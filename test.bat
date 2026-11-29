@echo off
title MarketGrid Commerce - Microservices Test Runner
color 0b
echo =========================================================================
echo             MARKETGRID COMMERCE - MICROSERVICES TEST RUNNER
echo =========================================================================
echo.
echo Launching Automated Test Suite (Unit, Integration, Contract)...
echo.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0run_all_tests.ps1"
echo.
pause

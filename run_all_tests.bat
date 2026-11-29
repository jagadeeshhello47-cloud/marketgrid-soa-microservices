@echo off
title MarketGrid Commerce - Review 3 Complete Test Runner (Unit, Integration, Contract)
color 0b
echo =========================================================================
echo    MARKETGRID COMMERCE (PS010) - REVIEW 3 COMPREHENSIVE TEST RUNNER
echo    Event: 24SDCS03R - SOA PROGRAMMING AND MICROSERVICES
echo =========================================================================
echo.
echo Launching Automated Test Suite (Unit, Integration, Contract Testing)...
echo.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0run_all_tests.ps1"
echo.
pause

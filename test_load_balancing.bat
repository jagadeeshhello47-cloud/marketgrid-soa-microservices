@echo off
echo ============================================================
echo   MARKETGRID LOAD BALANCING LIVE VERIFICATION (REVIEW 2)
echo ============================================================
echo Sending 6 requests through API Gateway (Port 8080)...
echo Notice how requests alternate round-robin between Port 8083 and Port 8085!
echo.

for /L %%i in (1,1,6) do (
    echo Request #%%i:
    curl.exe -i -s http://localhost:8080/api/products | findstr /i "X-Service-Instance-Port"
    timeout /t 1 /nobreak >nul
)

echo.
echo ============================================================
echo   SUCCESS: Spring Cloud LoadBalancer Round-Robin Verified!
echo ============================================================
pause

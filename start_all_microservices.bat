@echo off
title MarketGrid Commerce - Master Launcher
cd /d "%~dp0"

echo ===================================================================
echo   MarketGrid Commerce - Multi-Tenant Microservices Launcher
echo ===================================================================
echo.

echo [1/6] Launching Eureka Server (Port 8761)...
start "Eureka Server [8761]" cmd /k "java -jar eureka-server\target\eureka-server-1.0.0-SNAPSHOT.jar"

echo Waiting 8 seconds for Eureka registry...
timeout /t 8 /nobreak >nul

echo [2/6] Launching User & Auth Service (Port 8081)...
start "User Service [8081]" cmd /k "java -jar user-service\target\user-service-1.0.0-SNAPSHOT.jar --spring.datasource.password=jagadeesh"

echo [3/6] Launching Vendor Service (Port 8082)...
start "Vendor Service [8082]" cmd /k "java -jar vendor-service\target\vendor-service-1.0.0-SNAPSHOT.jar --spring.datasource.password=jagadeesh"

echo [4/6] Launching Product Service (Port 8083)...
start "Product Service [8083]" cmd /k "java -jar product-service\target\product-service-1.0.0-SNAPSHOT.jar --spring.datasource.password=jagadeesh"

echo [5/6] Launching Order Service (Port 8084)...
start "Order Service [8084]" cmd /k "java -jar order-service\target\order-service-1.0.0-SNAPSHOT.jar --spring.datasource.password=jagadeesh"

echo Waiting 5 seconds...
timeout /t 5 /nobreak >nul

echo [6/6] Launching API Gateway (Port 8080)...
start "API Gateway [8080]" cmd /k "java -jar api-gateway\target\api-gateway-1.0.0-SNAPSHOT.jar"

echo Launching Web Storefront & Proxy (Port 3000)...
start "Web Storefront [3000]" cmd /k "node frontend/server.js"

echo.
echo ===================================================================
echo   ALL 7 SERVICES STARTED!
echo   Frontend Portal : http://localhost:3000
echo   Eureka Registry : http://localhost:8761
echo   Postman BaseUrl : http://localhost:3000/api
echo ===================================================================
pause

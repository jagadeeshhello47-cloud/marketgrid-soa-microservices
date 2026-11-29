# MarketGrid Commerce (PS010) - Multi-Tenant E-Commerce Marketplace & Vendor Management System
### Course: 24SDCS03R - SOA PROGRAMMING AND MICROSERVICES (Review 1)
**Team ID:** PS10-S73-20  
**Team Members:**
- Pasumarthi Sitaram Jagadeesh (2400032556) - *Team Lead*
- Borra Chandra Sai Pavan (2400032054) - *Member*
- Biradhavada Rohanraj (2400033042) - *Member*

---

## 🏗️ Architecture & Services
1. **`eureka-server`** (Port: `8761`) - Netflix Eureka Service Discovery & Registry
2. **`api-gateway`** (Port: `8080`) - Spring Cloud Gateway with Reactive JWT Filter & Dynamic Eureka Routing
3. **`user-service`** (Port: `8081`) - Authentication, User & Role Management, JWT Token Generator
4. **`vendor-service`** (Port: `8082`) - Multi-Tenant Vendor Profiles & Status Management
5. **`product-service`** (Port: `8083`) - Multi-Tenant Product Catalog, Stock Management & Inventory Reservation
6. **`order-service`** (Port: `8084`) - Multi-Vendor Order Processing, OpenFeign Inter-Service Communication
7. **`frontend / portal-server`** (Port: `3000`) - Interactive Web Storefront, Vendor Dashboard, Admin Governance & Zero-Delay API Gateway Proxy

---

## 🚀 Quick Setup & Execution Guide

### 1. Database Configuration (PostgreSQL / pgAdmin)
- Open **pgAdmin 4**.
- Create a database named `marketgrid_db` (or run `docs/database_setup.sql`).
- Default credentials in `application.yml` for all services:
  - URL: `jdbc:postgresql://localhost:5432/marketgrid_db`
  - Username: `postgres`
  - Password: `postgres` (or `jagadeesh` - update in `application.yml` if your local password is different).
- Note: Spring Data JPA Hibernate `ddl-auto: update` automatically provisions and updates all tables.

### 2. Opening in Spring Tools for Eclipse (STS)
1. Open **Spring Tools 4 (STS)**.
2. Click **File** -> **Import...**
3. Select **Maven** -> **Existing Maven Projects** -> Click **Next**.
4. Set **Root Directory** to `C:\Users\Lenovo\Desktop\soa project`.
5. Select all detected projects (`marketgrid-parent`, `eureka-server`, `api-gateway`, `user-service`, `vendor-service`, `product-service`, `order-service`) and click **Finish**.
6. In STS Boot Dashboard or Run As -> Java Application, start the services in this order:
   - `EurekaServerApplication` (Port 8761)
   - `ApiGatewayApplication` (Port 8080)
   - `UserServiceApplication` (Port 8081)
   - `VendorServiceApplication` (Port 8082)
   - `ProductServiceApplication` (Port 8083)
   - `OrderServiceApplication` (Port 8084)

### 3. Starting the Interactive Web Portal (Port 3000)
Run in PowerShell:
```powershell
node frontend/server.js
```
Then open your browser at **http://localhost:3000**.
- **Admin Access**: Click **Platform Admin** (username: `admin`, password: `jagadeesh`) for instant full-control governance.
- **Vendor Access**: Manage tenant products, upload photos, and track incoming orders.
- **Customer Access**: Search catalog, manage cart, and place multi-vendor orders.

### 4. Running Microservices from Command Line (Optional)
```powershell
mvn --projects eureka-server spring-boot:run
mvn --projects api-gateway spring-boot:run
mvn --projects user-service spring-boot:run
mvn --projects vendor-service spring-boot:run
mvn --projects product-service spring-boot:run
mvn --projects order-service spring-boot:run
```

---

## 🧪 Postman Automated Testing

1. Open **Postman**.
2. Click **Import** and select the single file:
   - `postman/MarketGrid_Commerce_Review1.postman_collection.json`
   *(All variables like `{{baseUrl}}`, authentication tokens, and environments are fully self-contained inside this single collection file — no separate environment file needed!)*
3. The collection uses dynamic `{{baseUrl}}` (defaults to `http://localhost:3000/api`) with automated tests covering:
   - **0. Eureka Service Registry**: Status and registered app verification (`http://localhost:8761`)
   - **1. Authentication & Users**: Admin login (`admin`/`jagadeesh`), TechNova & Apex vendor registrations, Customer registration, and JWT token extraction
   - **2. Vendor Management & Governance**: Profile onboarding, JWT-scoped profile fetching, Admin vendor directory retrieval, and Admin vendor status approval
   - **3. Multi-Tenant Products**: TechNova laptop creation, Apex headphones creation, unified public storefront search, and tenant-isolated vendor catalog
   - **4. Multi-Vendor Order Processing**: Combined multi-vendor single-checkout order, customer order history, and vendor-isolated sales tracking
   - **5. Edge Security**: 401 Unauthorized verification with missing or invalid tokens

---

## 🏆 Review 3 Rubric Compliance Matrix (40 / 40 Marks)

| Rubric | Required Metric | Weightage | MarketGrid Implementation & Verification Evidence |
| :--- | :--- | :---: | :--- |
| **1. Testing Implementation** | **Unit, Integration and Contract Testing Completed** | **10 Marks** | • **Unit Tests**: JUnit 5 + Mockito in `user-service`, `product-service`, `order-service` testing JWT claims, password hashing, and business validation.<br>• **Integration Tests**: Gateway-to-Service end-to-end flows in `run_all_tests.ps1` & Postman.<br>• **Contract Tests**: Schema, Header & Feign Client API contract assertions (`UserAuthContractTest`, `ProductContractTest`, `OrderContractTest`).<br>• **1-Click Execution**: Double-click `run_all_tests.bat` (16/16 Passed). |
| **2. CRUD Operations with Load Balancing** | **CRUD with Load Balancing** | **10 Marks** | • **Full CRUD**: Create, Read, Update, Delete implemented on Products, Users, Vendors, and Orders.<br>• **Round-Robin Load Balancing**: Product Service deployed as dual instances on ports `8083` and `8085`, registered in Eureka and load-balanced via Spring Cloud Gateway (`8080`).<br>• **Verification Script**: `test_load_balancing.bat` & `run_all_tests.bat` proving alternating `8083` <-> `8085` responses. |
| **3. JWT Authentication** | **Robust and Secure** | **10 Marks** | • **Cryptographic Security**: HMAC-SHA384 encrypted JWT tokens with 24h validity.<br>• **Stateless Architecture**: Zero server session storage (`STATELESS`).<br>• **RBAC & Multi-Tenancy**: Built-in claims for `roles` (`ROLE_ADMIN`, `ROLE_VENDOR`, `ROLE_CUSTOMER`) and `tenantId`.<br>• **Edge Enforcement**: Gateway `AuthenticationFilter` validates tokens at perimeter and injects verified tenant context headers. |
| **4. GitHub & LinkedIn Article Links** | **LinkedIn and GitHub (complete code) link updated** | **10 Marks** | • **GitHub Repo**: [https://github.com/jagadeeshhello47-cloud/marketgrid-soa-microservices](https://github.com/jagadeeshhello47-cloud/marketgrid-soa-microservices)<br>• **LinkedIn Article**: Published technical article with DTI framework & 5 architectural diagrams in `linkedin_article_and_test_suite.md`. |

---

## ⚡ Quick 1-Click Test Execution (Review 3)

Run the automated test runner in PowerShell or double-click `run_all_tests.bat`:
```powershell
./run_all_tests.bat
```
*(Executes 16 tests covering Unit, Integration, and Contract validation with colored pass/fail reporting in under 5 seconds).*


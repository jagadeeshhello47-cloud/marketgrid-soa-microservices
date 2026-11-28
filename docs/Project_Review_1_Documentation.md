# 24SDCS03R - SOA PROGRAMMING AND MICROSERVICES
## Internal Review – 1 Project Report & Technical Specification

---

### Project Metadata
* **Course Code & Title:** 24SDCS03R - SOA PROGRAMMING AND MICROSERVICES
* **Academic Year / Semester:** 2026-2027 / Odd Sem
* **Use Case Title:** **PS010 : Multi-Tenant E-Commerce Marketplace & Vendor Management System**
* **Project Name:** **MarketGrid Commerce**
* **Team Name:** **PS10-S73-20**
* **Section / Venue:** S73
* **Team Members:**
  1. **PASUMARTHI SITARAM JAGADEESH** (Student ID: **2400032556**) - *Team Lead*
  2. **BORRA CHANDRA SAI PAVAN** (Student ID: **2400032054**) - *Member*
  3. **BIRADHAVADA ROHANRAJ** (Student ID: **2400033042**) - *Member*

---

## 1. Problem Analysis & Requirement Specification (Rubric 1 - 10 Marks)

### 1.1 Business Context & Problem Statement
The enterprise **MarketGrid Commerce** seeks to deploy an enterprise-grade multi-tenant e-commerce platform where independent vendors can register, establish verified business profiles, list products, and independently manage stock, while prospective customers interact with a unified marketplace storefront.

In traditional monolithic systems, multi-tenancy is hampered by:
1. **Lack of Tenant Data Isolation**: Critical business data, catalog entries, and customer sales can be cross-pollinated or leaked across competing vendors.
2. **Coupled Database Bottlenecks**: High traffic on vendor catalog management degrades customer checkout responsiveness.
3. **Complex Multi-Vendor Cart Execution**: When a customer places an order containing items from multiple distinct sellers, the system must atomically verify stock, deduct inventory per seller, calculate individual seller commission/subtotals, and maintain seller-specific fulfillment pipelines.

### 1.2 Functional Requirements (FRS)
* **FR1 - User & Role Management**: System shall register users with distinct roles (`ROLE_CUSTOMER`, `ROLE_VENDOR`, `ROLE_ADMIN`). Vendors are assigned a unique, immutable `tenantId`.
* **FR2 - Authentication & Session**: Passwords must be cryptographically hashed via BCrypt. Successful login generates a stateless HMAC-SHA256 JWT token embedding user identity, roles, and tenant ID.
* **FR3 - Vendor Profile Onboarding**: Vendors can submit business registration details (GSTIN, business address, contact points) that are scoped to their `tenantId`.
* **FR4 - Multi-Tenant Product Management**:
  - Vendors can create, update, and manage catalog items belonging strictly to their `tenantId`.
  - Customers can browse and search all active products across all marketplace vendors in a unified catalog.
* **FR5 - Stock Reservation & Atomic Inventory Control**: Inter-service atomic reservation ensures that if stock is insufficient for any vendor item during checkout, the entire order transaction is rejected.
* **FR6 - Multi-Vendor Order Processing**: Customers can submit an order with products from multiple distinct vendors in a single checkout. The order is split into itemized vendor tracking entries.
* **FR7 - Tenant-Specific Order Visibility**: When a vendor queries their order dashboard, they only view order items belonging to their `tenantId`.

### 1.3 Non-Functional Requirements (NFRS)
* **NFR1 - Modularity & Scalability**: Decomposed into 6 independent services communicating via standard REST APIs.
* **NFR2 - Zero-Trust Edge Security**: Security verification occurs at the API Gateway; downstream services consume authenticated context through verified request headers.
* **NFR3 - High Availability & Fault Tolerance**: Netflix Eureka service registry ensures automatic instance discovery without static endpoint hardcoding.
* **NFR4 - Performance**: Asynchronous, non-blocking gateway routing based on Spring WebFlux.
* **NFR5 - Data Integrity**: PostgreSQL transactional isolation (`@Transactional`) guarantees consistent stock reduction during high-concurrency order placement.

---

## 2. Microservice Identification & Service Discovery (Rubric 2 - 10 Marks)

### 2.1 Microservice Inventory

| Service Name | Port | Description | Technology Stack |
|---|---|---|---|
| **eureka-server** | `8761` | Service Registry & Discovery Engine | Spring Boot 3, Spring Cloud Netflix Eureka Server |
| **api-gateway** | `8080` | Unified Edge Gateway & Centralized Security Filter | Spring Cloud Gateway (Reactive), JJWT |
| **user-service** | `8081` | Authentication, RBAC & Tenant-Aware JWT Provider | Spring Boot 3, Spring Security 6, Spring Data JPA, PostgreSQL |
| **vendor-service** | `8082` | Vendor Profiles & Tenant Business Management | Spring Boot 3, Spring Data JPA, PostgreSQL |
| **product-service** | `8083` | Multi-Tenant Catalog & Real-Time Stock Management | Spring Boot 3, Spring Data JPA, PostgreSQL |
| **order-service** | `8084` | Multi-Vendor Checkout & OpenFeign Stock Orchestration | Spring Boot 3, Spring Data JPA, Spring Cloud OpenFeign, PostgreSQL |
| **frontend / portal-server** | `3000` | Interactive Web Storefront, Vendor Dashboard, Admin Governance & Zero-Delay Local Gateway Proxy | HTML5, Bootstrap 5, Vanilla JS, Node.js HTTP Proxy |

### 2.2 Service Discovery Workflow with Netflix Eureka
1. **Startup**: `eureka-server` boots on port `8761`.
2. **Registration**: Every client service (`api-gateway`, `user-service`, etc.) sends a periodic heartbeat (every 30s) containing its service ID, IP address, and port to `http://localhost:8761/eureka/`.
3. **Dynamic Resolution**: When `api-gateway` routes a call to `/api/products/**`, it queries Eureka using `lb://PRODUCT-SERVICE` and dispatches traffic to an active, healthy instance without knowing fixed IP addresses.

---

## 3. JWT Authentication & Tenant Security (Rubric 3 - 10 Marks)

### 3.1 Token Generation & Claims Structure
Authentication is powered by the JSON Web Token (JJWT 0.12.6) specification:
* **Algorithm**: HMAC-SHA256 with a 256-bit cryptographic key.
* **Token Claims**:
  - `sub`: Username (Subject)
  - `userId`: Numeric Primary Key of the user
  - `roles`: Role of user (`ROLE_CUSTOMER`, `ROLE_VENDOR`, `ROLE_ADMIN`)
  - `tenantId`: Unique Tenant Identifier (e.g. `TENANT_V1`) for vendors, null for customers
  - `iat`: Timestamp of issue
  - `exp`: Expiration (24 hours)

### 3.2 Token Generation Code Snippet (`user-service`)
```java
Map<String, Object> claims = new HashMap<>();
claims.put("userId", user.getId());
claims.put("roles", user.getRole().name());
claims.put("tenantId", user.getTenantId() != null ? user.getTenantId() : "");
claims.put("email", user.getEmail());

return Jwts.builder()
        .claims(claims)
        .subject(user.getUsername())
        .issuedAt(now)
        .expiration(expiryDate)
        .signWith(getSigningKey())
        .compact();
```

---

## 4. API Gateway Configuration (Rubric 4 - 10 Marks)

### 4.1 Route Predicates & Discovery Routing (`application.yml`)
```yaml
spring:
  cloud:
    gateway:
      discovery:
        locator:
          enabled: true
          lower-case-service-id: true
      routes:
        - id: auth-service-route
          uri: lb://USER-SERVICE
          predicates:
            - Path=/api/auth/**
          filters:
            - AuthenticationFilter

        - id: user-service-route
          uri: lb://USER-SERVICE
          predicates:
            - Path=/api/users/**
          filters:
            - AuthenticationFilter

        - id: vendor-service-route
          uri: lb://VENDOR-SERVICE
          predicates:
            - Path=/api/vendors/**
          filters:
            - AuthenticationFilter

        - id: product-service-route
          uri: lb://PRODUCT-SERVICE
          predicates:
            - Path=/api/products/**
          filters:
            - AuthenticationFilter

        - id: order-service-route
          uri: lb://ORDER-SERVICE
          predicates:
            - Path=/api/orders/**
          filters:
            - AuthenticationFilter
```

### 4.2 Centralized Reactive JWT Filter (`AuthenticationFilter.java`)
The Gateway intercepts every incoming HTTP request:
1. **Open Endpoint Bypass**: If request is for `/api/auth/**` or public catalog browsing (`GET /api/products`), the request bypasses the security filter.
2. **Bearer Token Validation**: Validates the Bearer token in the `Authorization` header.
3. **Context Header Injection**: Extracts claims and injects them into downstream HTTP headers:
   - `X-User-Id`
   - `X-User-Role`
   - `X-Tenant-Id`
   - `X-User-Name`

---

## 5. LinkedIn Article & Design Thinking (Rubric 5 - 10 Marks)
A comprehensive technical article featuring the 5 stages of Design Thinking & Innovation (Empathize, Define, Ideate, Prototype, Test) has been created at:
`docs/LinkedIn_Article_DTI_Review1.md`

Project Lead Pasumarthi Sitaram Jagadeesh will submit the published LinkedIn URL on the academic portal ([https://academics.klef.in/klef](https://academics.klef.in/klef)) as required.

---

## 6. MooC Completion & Postman Testing Suite (Rubric 6 - 10 Marks)

### 6.1 MooC Progress
- **Coursera**: *Java Microservices with Spring Boot* - Course Module Track.
- **Archis Academy**: *Microservices with Spring Boot*.

### 6.2 Postman Test Suite (`MarketGrid_Commerce_Review1.postman_collection.json`)
Located in `postman/MarketGrid_Commerce_Review1.postman_collection.json`. It includes 12 automated API requests covering:
1. `GET Eureka Server Dashboard`
2. `POST Register Vendor 1 (TechNova)`
3. `POST Register Vendor 2 (Apex Audio)`
4. `POST Register Customer (John Doe)`
5. `POST Login as Vendor 1 (Captures JWT & Tenant ID)`
6. `POST Login as Vendor 2 (Captures JWT & Tenant ID)`
7. `POST Login as Customer (Captures Customer JWT)`
8. `POST Onboard Vendor Profile (Vendor 1)`
9. `POST Create Product for Vendor 1 (Ultra Laptop)`
10. `POST Create Product for Vendor 2 (Noise Cancelling Headphones)`
11. `GET Customer Browses Unified Catalog (Public)`
12. `POST Customer Places Multi-Vendor Order (Items from both Vendor 1 & 2)`
13. `GET Customer Order History`
14. `GET Vendor 1 Order Dashboard (Tenant-Isolated View)`
15. `GET Unauthorized Access Test (Verifies 401 response)`

---

## 7. Execution & Spring Tool Suite (STS) Setup Guide

### 7.1 Database Preparation (pgAdmin)
1. Open **pgAdmin 4**.
2. Connect to your PostgreSQL server.
3. Right click **Databases** -> **Create** -> **Database...** -> Name it `marketgrid_db` -> Click **Save**.
4. (Optional) Run `docs/database_setup.sql` in the Query Tool. Spring Boot JPA will automatically create and update the schemas.

### 7.2 Importing into Spring Tools for Eclipse (STS)
1. Open STS (Spring Tools 4).
2. Go to **File** -> **Import...**
3. Select **Maven** -> **Existing Maven Projects** -> Click **Next**.
4. In **Root Directory**, browse to `C:\Users\Lenovo\Desktop\soa project`.
5. STS will detect the 6 child modules + parent POM:
   - `marketgrid-parent`
   - `eureka-server`
   - `api-gateway`
   - `user-service`
   - `vendor-service`
   - `product-service`
   - `order-service`
6. Click **Finish**.

### 7.3 Startup Order in STS Boot Dashboard / Command Line
Start the services in the following order:
1. **`EurekaServerApplication`** (`eureka-server` - Port 8761) -> Wait 5-10 seconds for registry to be ready.
2. **`ApiGatewayApplication`** (`api-gateway` - Port 8080)
3. **`UserServiceApplication`** (`user-service` - Port 8081)
4. **`VendorServiceApplication`** (`vendor-service` - Port 8082)
5. **`ProductServiceApplication`** (`product-service` - Port 8083)
6. **`OrderServiceApplication`** (`order-service` - Port 8084)

Verify Eureka Dashboard: Open `http://localhost:8761` in your browser. All registered services will display under "Instances currently registered with Eureka".

### 7.4 Starting the Interactive Web Portal (Port 3000)
```powershell
node frontend/server.js
```
Open `http://localhost:3000` in Google Chrome or any browser.
- Includes 1-click **Platform Admin** fast access (`admin` / `jagadeesh`).
- Vendor onboarding and product image upload controls.
- Real-time zero-delay proxying to backend microservices.

---
*Report prepared for 24SDCS03R Project Review 1 Jury Evaluation.*

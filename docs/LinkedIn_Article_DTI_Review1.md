# 🚀 Engineering a Multi-Tenant E-Commerce Marketplace with Spring Boot, Spring Cloud, and Design Thinking (DTI)

**Author / Team Lead:** Pasumarthi Sitaram Jagadeesh (Reg No: 2400032556)  
**Team Members:** Borra Chandra Sai Pavan (2400032054), Biradhavada Rohanraj (2400033042)  
**Team ID:** PS10-S73-20 | **Course:** 24SDCS03R - SOA Programming and Microservices  
**Project:** PS010 - Multi-Tenant E-Commerce Marketplace & Vendor Management System (MarketGrid Commerce)  

---

### 🌟 Executive Summary & Introduction
The rapid rise of global e-commerce has exposed severe structural limitations in traditional monolithic systems. Centralized platforms often struggle to scale independent vendor operations, guarantee secure tenant data isolation, and orchestrate complex multi-vendor checkouts without race conditions or system-wide bottlenecks.

As part of our **SOA Programming and Microservices** curriculum at **KLEF (KL University)**, our team engineered **MarketGrid Commerce**—a resilient, highly modular, cloud-native multi-tenant marketplace platform built upon **Java 21**, **Spring Boot 3**, **Spring Cloud (Netflix Eureka & Spring Cloud Gateway)**, **PostgreSQL**, and **Zero-Trust JWT Security**.

In this article, we reflect on our engineering journey through the lens of the **Design Thinking and Innovation (DTI)** framework: *Empathize, Define, Ideate, Prototype, and Test*.

---

### 🧭 The Design Thinking & Innovation (DTI) Journey

#### 1. Empathize: Understanding the Vendor & Shopper Dilemma
During our initial user research, we identified two conflicting personas in online retail:
* **The Independent Vendor**: Needs autonomous catalog control, accurate real-time inventory tracking, and guaranteed privacy. A vendor should never have their sales figures, margins, or customer data visible to competing vendors sharing the same marketplace.
* **The Marketplace Shopper**: Expects a seamless, unified shopping cart. If a customer buys a laptop sleeve from Vendor A and wireless earbuds from Vendor B, they want a single order confirmation, unified payment, and transparent item-level fulfillment tracking.

Traditional architectures either isolate vendors into disjointed siloed databases (which destroys unified search and checkout) or throw everyone into a single flat database schema (which risks critical multi-tenant data leaks).

#### 2. Define: The Core Architectural Problem Statement
> *"How might we architect a distributed, fault-tolerant microservices platform that enables autonomous multi-tenant vendor operations with cryptographic tenant isolation, while simultaneously delivering a unified customer storefront and reliable multi-vendor order execution?"*

Key technical requirements established:
1. **Dynamic Service Discovery**: Zero static IP/port dependencies across microservices.
2. **Edge Security**: Centralized JWT authentication filter at the API Gateway propagating verified identity headers downstream.
3. **Tenant Data Isolation**: Strict scoping of inventory, catalogs, and sales records by `tenantId`.
4. **Resilient Inter-Service Communication**: Distributed stock reservation and cart fulfillment without inventory overselling.

#### 3. Ideate: Architectural Patterns and Innovations
To solve these challenges, we brainstormed and designed an asynchronous, service-oriented microservices blueprint:
* **Netflix Eureka Service Registry**: Eliminates hardcoded endpoint addresses. All services autonomously register their health and IP with Eureka (`eureka-server` on port 8761).
* **Spring Cloud Gateway with Reactive JWT Filter**: Sits as the unified entry point on port 8080. It handles rate limiting, CORS, validates incoming HMAC-SHA256 JWT tokens, decodes roles (`ROLE_CUSTOMER`, `ROLE_VENDOR`, `ROLE_ADMIN`) and tenant claims, and injects clean upstream headers (`X-User-Id`, `X-User-Role`, `X-Tenant-Id`) into downstream requests.
* **OpenFeign Declarative REST Clients**: Enables synchronous, type-safe inter-service orchestration between the Order Service and Product Service.
* **Partitioned Multi-Tenant Domain Models**: Each microservice maintains its dedicated persistence boundary backed by PostgreSQL, ensuring that vendor inventory queries are always bounded by `tenantId` parameters.

```
       [ Client Application / Postman ]
                     │
            (Port 8080 - HTTP)
                     ▼
       ┌───────────────────────────────┐
       │     Spring Cloud Gateway      │
       │  - Route Predicates (lb://)   │
       │  - Reactive JWT Auth Filter   │
       └───────┬───────────────┬───────┘
               │               │
      (Service Discovery)      │ (Dispatched Microservice Calls)
               ▼               ▼
       ┌───────────────┐  ┌───────────────────────────────────────────────┐
       │ Netflix Eureka│  │ • User Service (Port 8081 - Auth & JWT)      │
       │   Registry    │  │ • Vendor Service (Port 8082 - Profiles)       │
       │  (Port 8761)  │  │ • Product Service (Port 8083 - Multi-Tenant)  │
       └───────────────┘  │ • Order Service (Port 8084 - Feign Checkout) │
                          └───────────────────────┬───────────────────────┘
                                                  │
                                                  ▼
                                      ┌───────────────────────┐
                                      │ PostgreSQL Database   │
                                      │   (marketgrid_db)     │
                                      └───────────────────────┘
```

#### 4. Prototype: Implementation & Tech Stack
We implemented the system using industry-standard enterprise tooling:
* **Java 21 LTS** & **Spring Boot 3.3.4**
* **Spring Cloud 2023.0.3 (Leyton)**
* **Spring Cloud Netflix Eureka Server**
* **Spring Cloud Gateway (WebFlux reactive engine)**
* **Spring Cloud OpenFeign**
* **Spring Security 6** with **JJWT 0.12.6**
* **Spring Data JPA / Hibernate 6**
* **PostgreSQL** relational database
* **Postman v2.1** automated test suite

**Key Microservices Implemented:**
1. `eureka-server` (Port 8761): Real-time heartbeats and instance health registry.
2. `api-gateway` (Port 8080): Intelligent load balancing and JWT authentication filter.
3. `user-service` (Port 8081): BCrypt-hashed credential management and custom tenant-aware JWT generation.
4. `vendor-service` (Port 8082): Vendor business verification and tenant profile onboarding.
5. `product-service` (Port 8083): Unified marketplace catalog alongside vendor-isolated inventory management and atomic stock reservation APIs.
6. `order-service` (Port 8084): Multi-vendor cart orchestration, order splitting, and itemized vendor fulfillment tracking.

#### 5. Test: Validation & Empirical Results
Using our automated Postman collection and Spring Tool Suite (STS), we conducted thorough validation:
1. **Service Registration**: All 5 services (`api-gateway`, `user-service`, `vendor-service`, `product-service`, `order-service`) successfully registered with the Eureka Dashboard.
2. **Security & RBAC Enforcement**:
   - Unauthorized calls directly received `401 Unauthorized`.
   - Customers attempting vendor-restricted endpoints received `403 Forbidden`.
   - Valid JWT tokens unlocked downstream routes with zero manual configuration.
3. **Multi-Vendor Order Execution**:
   - Vendor 1 listed a *Flagship Pro Laptop* (Tenant: `TENANT_TECH`).
   - Vendor 2 listed an *Ergonomic Wireless Mouse* (Tenant: `TENANT_ACCESSORIES`).
   - A single customer placed a combined order containing items from both vendors.
   - The Order Service invoked the Product Service via OpenFeign, atomically decremented inventory across both vendors, and generated itemized records.
   - Vendor 1's portal strictly returned only the laptop order item, and Vendor 2 strictly saw only the mouse order item—confirming **flawless tenant data isolation**!

---

### 💡 Key Takeaways & Innovations
* **Zero-Trust Edge Security**: Decoupled authentication from business logic. Downstream services do not need to repeatedly verify cryptographic keys or talk to authentication databases; they trust sanitized headers injected by the API Gateway.
* **High Modularity & Independent Scalability**: If order volume surges during a holiday sale, `order-service` and `product-service` can be scaled horizontally without touching the vendor onboarding or user authentication nodes.
* **Design Thinking in System Architecture**: DTI provided the guiding principles to prioritize real user pain points (vendor isolation and unified shopping) instead of merely writing code in isolation.

---

### 👥 Acknowledgements
We express our heartfelt gratitude to the faculty and course coordinators of **24SDCS03R - SOA Programming and Microservices** at KL University for their continuous mentorship, structured rubrics, and encouragement to pursue industry-grade microservice implementations.

#Microservices #SpringBoot #Java21 #SpringCloud #Eureka #APIGateway #JWT #MultiTenancy #PostgreSQL #DesignThinking #DTI #KLEF #SoftwareEngineering #CloudArchitecture

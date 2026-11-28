-- =============================================================================
-- MarketGrid Commerce - PostgreSQL Database Setup Script
-- PS010: Multi-Tenant E-Commerce Marketplace & Vendor Management System
-- Course: 24SDCS03R - SOA PROGRAMMING AND MICROSERVICES (Review 1)
-- =============================================================================

-- 1. Create the Database (Run this in pgAdmin or psql)
-- If the database already exists, you can skip this step or connect to 'marketgrid_db'
SELECT 'CREATE DATABASE marketgrid_db'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'marketgrid_db')\gexec

-- Connect to marketgrid_db
\c marketgrid_db;

-- =============================================================================
-- 2. Schema / Table Definitions
-- Note: Spring Boot JPA (Hibernate ddl-auto: update) will also auto-generate
-- these tables upon startup, but these explicit definitions ensure schemas
-- and indexes are properly optimized.
-- =============================================================================

-- Table: users (Managed by user-service)
CREATE TABLE IF NOT EXISTS users (
    id BIGSERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(30) NOT NULL,
    tenant_id VARCHAR(100),
    full_name VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);
CREATE INDEX IF NOT EXISTS idx_users_tenant_id ON users(tenant_id);

-- Table: vendor_profiles (Managed by vendor-service)
CREATE TABLE IF NOT EXISTS vendor_profiles (
    id BIGSERIAL PRIMARY KEY,
    tenant_id VARCHAR(100) UNIQUE NOT NULL,
    business_name VARCHAR(150) NOT NULL,
    registration_number VARCHAR(100),
    contact_email VARCHAR(100) NOT NULL,
    contact_phone VARCHAR(30),
    address TEXT,
    status VARCHAR(30) NOT NULL DEFAULT 'APPROVED',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_vendors_tenant_id ON vendor_profiles(tenant_id);
CREATE INDEX IF NOT EXISTS idx_vendors_status ON vendor_profiles(status);

-- Table: products (Managed by product-service)
CREATE TABLE IF NOT EXISTS products (
    id BIGSERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    price NUMERIC(12, 2) NOT NULL,
    stock_quantity INTEGER NOT NULL,
    category VARCHAR(100),
    tenant_id VARCHAR(100) NOT NULL,
    sku VARCHAR(100),
    status VARCHAR(30) NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_products_tenant_id ON products(tenant_id);
CREATE INDEX IF NOT EXISTS idx_products_status ON products(status);
CREATE INDEX IF NOT EXISTS idx_products_category ON products(category);

-- Table: orders (Managed by order-service)
CREATE TABLE IF NOT EXISTS orders (
    id BIGSERIAL PRIMARY KEY,
    order_number VARCHAR(100) UNIQUE NOT NULL,
    customer_id BIGINT NOT NULL,
    customer_username VARCHAR(100),
    shipping_address TEXT NOT NULL,
    total_amount NUMERIC(12, 2) NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'PLACED',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_orders_customer_id ON orders(customer_id);
CREATE INDEX IF NOT EXISTS idx_orders_order_number ON orders(order_number);

-- Table: order_items (Managed by order-service)
CREATE TABLE IF NOT EXISTS order_items (
    id BIGSERIAL PRIMARY KEY,
    order_id BIGINT NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
    product_id BIGINT NOT NULL,
    product_name VARCHAR(200) NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price NUMERIC(12, 2) NOT NULL,
    subtotal NUMERIC(12, 2) NOT NULL,
    vendor_tenant_id VARCHAR(100) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_order_items_vendor_tenant_id ON order_items(vendor_tenant_id);
CREATE INDEX IF NOT EXISTS idx_order_items_order_id ON order_items(order_id);

-- =============================================================================
-- Verification Output
-- =============================================================================
SELECT 'MarketGrid Commerce schema successfully verified and initialized.' AS result;

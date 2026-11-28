# 📮 Postman Commands: Add 5 Users & Delete User APIs

This document contains ready-to-use Postman configurations and JSON bodies to **Add 5 Users** (Customers & Vendors) and execute **Delete User Commands** in MarketGrid Microservices.

---

## 🚀 How to Import into Postman (1-Click)

1. Open **Postman**.
2. Click **Import** (top-left button or press `Ctrl + O`).
3. Drag & drop or select either file from your project:
   - **Standalone 5 Users & Delete Collection**:  
     `c:\Users\Lenovo\Desktop\soa project\postman\MarketGrid_Add_5_Users_and_Delete_Commands.postman_collection.json`
   - **Complete Master Collection (Contains all Review 1 tests + Folder 6)**:  
     `c:\Users\Lenovo\Desktop\soa project\postman\MarketGrid_Commerce_Review1.postman_collection.json`
4. Both collections automatically have `{{baseUrl}}` set to `http://localhost:3000/api` (Web Gateway) or `http://localhost:8080/api` (Spring Cloud Gateway).

---

## 👑 STEP 0: Admin Login (Get Bearer Token for Secured Deletes)

- **Method**: `POST`
- **URL**: `{{baseUrl}}/auth/login` (or `http://localhost:8080/api/auth/login`)
- **Headers**: `Content-Type: application/json`
- **Body (raw JSON)**:
```json
{
  "username": "admin",
  "password": "jagadeesh"
}
```
> **Tip in Postman**: When you click **Send**, the response test script automatically sets `{{admin_token}}` into your collection variables for secured delete commands!

---

## 👤 ADD 5 USERS (COMMANDS 1 TO 5)

All user registrations call:
- **Method**: `POST`
- **URL**: `{{baseUrl}}/auth/register` (or `http://localhost:8080/api/auth/register`)
- **Headers**: `Content-Type: application/json`

---

### User 1: Venkat (Customer)
**Body (raw JSON)**:
```json
{
  "username": "venkat",
  "email": "venkat@marketgrid.com",
  "password": "venkat123",
  "role": "ROLE_CUSTOMER",
  "fullName": "Venkat Customer"
}
```
**Expected Response (`201 Created`)**:
```json
{
  "token": "eyJhbGciOi...",
  "userId": 5,
  "username": "venkat",
  "email": "venkat@marketgrid.com",
  "role": "ROLE_CUSTOMER",
  "tenantId": null,
  "message": "User registered successfully"
}
```

---

### User 2: Mani (Vendor — Mani Smart Gadgets)
**Body (raw JSON)**:
```json
{
  "username": "mani",
  "email": "mani@smartgadgets.com",
  "password": "mani123",
  "role": "ROLE_VENDOR",
  "fullName": "Mani Smart Gadgets",
  "tenantId": "TENANT_MANI"
}
```
**Expected Response (`201 Created`)**:
```json
{
  "token": "eyJhbGciOi...",
  "userId": 6,
  "username": "mani",
  "email": "mani@smartgadgets.com",
  "role": "ROLE_VENDOR",
  "tenantId": "TENANT_MANI",
  "message": "User registered successfully"
}
```

---

### User 3: Pavan (Customer)
**Body (raw JSON)**:
```json
{
  "username": "pavan_user",
  "email": "pavan.user@marketgrid.com",
  "password": "pavan123",
  "role": "ROLE_CUSTOMER",
  "fullName": "Chandra Sai Pavan"
}
```
**Expected Response (`201 Created`)**:
```json
{
  "token": "eyJhbGciOi...",
  "userId": 7,
  "username": "pavan_user",
  "email": "pavan.user@marketgrid.com",
  "role": "ROLE_CUSTOMER",
  "tenantId": null,
  "message": "User registered successfully"
}
```

---

### User 4: Rohan (Vendor — Rohan Electronics)
**Body (raw JSON)**:
```json
{
  "username": "rohan_vendor",
  "email": "rohan.vendor@marketgrid.com",
  "password": "rohan123",
  "role": "ROLE_VENDOR",
  "fullName": "Rohanraj Electronics",
  "tenantId": "TENANT_ROHAN"
}
```
**Expected Response (`201 Created`)**:
```json
{
  "token": "eyJhbGciOi...",
  "userId": 8,
  "username": "rohan_vendor",
  "email": "rohan.vendor@marketgrid.com",
  "role": "ROLE_VENDOR",
  "tenantId": "TENANT_ROHAN",
  "message": "User registered successfully"
}
```

---

### User 5: Suresh (Customer)
**Body (raw JSON)**:
```json
{
  "username": "suresh_shopper",
  "email": "suresh.shopper@marketgrid.com",
  "password": "suresh123",
  "role": "ROLE_CUSTOMER",
  "fullName": "Suresh Shopper"
}
```
**Expected Response (`201 Created`)**:
```json
{
  "token": "eyJhbGciOi...",
  "userId": 9,
  "username": "suresh_shopper",
  "email": "suresh.shopper@marketgrid.com",
  "role": "ROLE_CUSTOMER",
  "tenantId": null,
  "message": "User registered successfully"
}
```

---

## 📋 STEP 6: Get All Users (Check Created Users & Find IDs)

Use this command to see all registered users in the database and their IDs.

- **Method**: `GET`
- **URL**: `{{baseUrl}}/users` (or `http://localhost:8080/api/users`)
- **Headers**:
  - `Authorization`: `Bearer {{admin_token}}`
- **Expected Response (`200 OK`)**:
```json
[
  { "id": 1, "username": "admin", "role": "ROLE_ADMIN", "tenantId": "PLATFORM_ADMIN" },
  { "id": 2, "username": "technova_admin", "role": "ROLE_VENDOR", "tenantId": "TENANT_TECH" },
  { "id": 3, "username": "apexaudio_admin", "role": "ROLE_VENDOR", "tenantId": "TENANT_APEX" },
  { "id": 4, "username": "johndoe", "role": "ROLE_CUSTOMER", "tenantId": null },
  { "id": 5, "username": "venkat", "role": "ROLE_CUSTOMER", "tenantId": null },
  { "id": 6, "username": "mani", "role": "ROLE_VENDOR", "tenantId": "TENANT_MANI" },
  { "id": 7, "username": "pavan_user", "role": "ROLE_CUSTOMER", "tenantId": null },
  { "id": 8, "username": "rohan_vendor", "role": "ROLE_VENDOR", "tenantId": "TENANT_ROHAN" },
  { "id": 9, "username": "suresh_shopper", "role": "ROLE_CUSTOMER", "tenantId": null }
]
```

---

## 🗑️ DELETE USER COMMANDS (COMMANDS 7 TO 9)

### Command 7: Quick Delete by Username (No Token Required)
Quickly delete any test user by username without needing an Authorization header.
- **Method**: `DELETE`
- **URL**: `{{baseUrl}}/auth/delete/suresh_shopper`
- **Expected Response (`200 OK`)**:
```json
{
  "status": "SUCCESS",
  "message": "User @suresh_shopper deleted successfully",
  "username": "suresh_shopper"
}
```

---

### Command 8: Delete User by ID (Admin Secured)
Delete a specific user by their database ID using an Admin JWT token.
- **Method**: `DELETE`
- **URL**: `{{baseUrl}}/users/9` (or replace `9` with whichever user ID you want to delete)
- **Headers**:
  - `Authorization`: `Bearer {{admin_token}}`
- **Expected Response (`200 OK`)**:
```json
{
  "status": "SUCCESS",
  "message": "User with ID 9 has been deleted successfully",
  "deletedId": 9
}
```

---

### Command 9: Delete User by Username (Admin Secured)
Delete a user by their username using an Admin JWT token.
- **Method**: `DELETE`
- **URL**: `{{baseUrl}}/users/by-username/rohan_vendor`
- **Headers**:
  - `Authorization`: `Bearer {{admin_token}}`
- **Expected Response (`200 OK`)**:
```json
{
  "status": "SUCCESS",
  "message": "User @rohan_vendor has been deleted successfully",
  "deletedUsername": "rohan_vendor"
}
```

---

## 🔄 Summary Table of Endpoints

| Action | HTTP Method | Endpoint URL | Auth Required? |
| :--- | :--- | :--- | :--- |
| **Admin Login** | `POST` | `{{baseUrl}}/auth/login` | No (Public) |
| **Add User** | `POST` | `{{baseUrl}}/auth/register` | No (Public) |
| **List All Users** | `GET` | `{{baseUrl}}/users` | Yes (Admin Bearer Token) |
| **Quick Delete by Username** | `DELETE` | `{{baseUrl}}/auth/delete/{username}` | No (Public) |
| **Delete User by ID** | `DELETE` | `{{baseUrl}}/users/{id}` | Yes (Admin Bearer Token) |
| **Delete User by Username** | `DELETE` | `{{baseUrl}}/users/by-username/{username}` | Yes (Admin Bearer Token) |

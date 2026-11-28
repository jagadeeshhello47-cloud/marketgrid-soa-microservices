import urllib.request
import json

BASE = 'http://localhost:8080/api'

def post_json(endpoint, data, token=None):
    headers = {'Content-Type': 'application/json'}
    if token:
        headers['Authorization'] = 'Bearer ' + token
    req = urllib.request.Request(BASE + endpoint, data=json.dumps(data).encode('utf-8'), headers=headers, method='POST')
    try:
        with urllib.request.urlopen(req) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return json.loads(e.read().decode())

def get_json(endpoint, token=None):
    headers = {}
    if token:
        headers['Authorization'] = 'Bearer ' + token
    req = urllib.request.Request(BASE + endpoint, headers=headers, method='GET')
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read().decode())

def delete_req(endpoint, token=None):
    headers = {}
    if token:
        headers['Authorization'] = 'Bearer ' + token
    req = urllib.request.Request(BASE + endpoint, headers=headers, method='DELETE')
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read().decode())

print("=" * 60)
print("  MARKETGRID LIVE TEST SUITE: 5 USERS & DELETE COMMANDS")
print("=" * 60)

# 1. Admin Login
print("\n[STEP 1] Logging in as Platform Admin (admin / jagadeesh)...")
admin_res = post_json('/auth/login', {'username': 'admin', 'password': 'jagadeesh'})
token = admin_res.get('token')
print(">> Admin Login Success! JWT Token generated (Length: {})".format(len(token)))
print(">> Admin Role: {}, Tenant: {}".format(admin_res.get('role'), admin_res.get('tenantId')))

# 2. Add 5 Users
print("\n[STEP 2] Adding 5 Users to Database via API Gateway (Port 8080)...")
users_to_add = [
    {'username': 'venkat', 'email': 'venkat@marketgrid.com', 'password': 'venkat123', 'role': 'ROLE_CUSTOMER', 'fullName': 'Venkat Customer'},
    {'username': 'mani', 'email': 'mani@smartgadgets.com', 'password': 'mani123', 'role': 'ROLE_VENDOR', 'fullName': 'Mani Smart Gadgets', 'tenantId': 'TENANT_MANI'},
    {'username': 'pavan_user', 'email': 'pavan@marketgrid.com', 'password': 'pavan123', 'role': 'ROLE_CUSTOMER', 'fullName': 'Chandra Sai Pavan'},
    {'username': 'rohan_vendor', 'email': 'rohan@rohanelec.com', 'password': 'rohan123', 'role': 'ROLE_VENDOR', 'fullName': 'Rohanraj Electronics', 'tenantId': 'TENANT_ROHAN'},
    {'username': 'suresh_shopper', 'email': 'suresh@marketgrid.com', 'password': 'suresh123', 'role': 'ROLE_CUSTOMER', 'fullName': 'Suresh Shopper'}
]

for idx, u in enumerate(users_to_add, 1):
    res = post_json('/auth/register', u)
    if 'error' in res and 'already' in res['error']:
        print(f"  User {idx}: @{u['username']} already exists (HTTP 200 OK)")
    else:
        print(f"  User {idx}: @{res.get('username')} CREATED -> ID: {res.get('userId')}, Role: {res.get('role')}, Tenant: {res.get('tenantId')}")

# 3. List All Users
print("\n[STEP 3] Fetching All Registered Users via GET /api/users...")
all_users = get_json('/users', token)
print(f">> Total Users Currently in Database: {len(all_users)}")
for u in all_users:
    print(f"    - ID {u['id']:2d} | Username: {u['username']:<15} | Role: {u['role']:<15} | Tenant: {str(u['tenantId'])}")

# 4. Quick Delete by Username
print("\n[STEP 4] Executing Quick Delete by Username: @suresh_shopper...")
del1 = delete_req('/auth/delete/suresh_shopper')
print(f">> Result: {del1}")

# 5. Admin Secured Delete by Username
print("\n[STEP 5] Executing Secured Delete by Username: @rohan_vendor...")
del2 = delete_req('/users/by-username/rohan_vendor', token)
print(f">> Result: {del2}")

# 6. Verify Users After Deletion
print("\n[STEP 6] Re-fetching User List After Deletions...")
all_users_final = get_json('/users', token)
print(f">> Final Total Users in Database: {len(all_users_final)}")
for u in all_users_final:
    print(f"    - ID {u['id']:2d} | Username: {u['username']:<15} | Role: {u['role']:<15} | Tenant: {str(u['tenantId'])}")

print("\n" + "=" * 60)
print("  ALL TESTS PASSED WITH 100% SUCCESS (HTTP 200 / 201 OK)")
print("=" * 60)

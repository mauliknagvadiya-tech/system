import pytest

def test_auth_flow(client):
    # 1. Register
    reg_payload = {"email": "test@example.com", "password": "password123"}
    reg_resp = client.post("/api/v1/auth/register", json=reg_payload)
    assert reg_resp.status_code in [200, 201]

    # 2. Login
    login_payload = {"email": "test@example.com", "password": "password123"}
    login_resp = client.post("/api/v1/auth/login", json=login_payload)
    assert login_resp.status_code == 200
    data = login_resp.json()
    assert "access_token" in data
    token = data["access_token"]

    # 3. Access protected route
    headers = {"Authorization": f"Bearer {token}"}
    tasks_resp = client.get("/api/v1/tasks", headers=headers)
    assert tasks_resp.status_code == 200

def test_unauthorized_access(client):
    # Test accessing tasks without token
    resp = client.get("/api/v1/tasks")
    assert resp.status_code == 401

def test_create_task(client):
    # Setup: Register and Login
    client.post("/api/v1/auth/register", json={"email": "task@ex.com", "password": "pass"})
    login_resp = client.post("/api/v1/auth/login", json={"email": "task@ex.com", "password": "pass"})
    token = login_resp.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create Task
    task_payload = {
        "title": "New Test Task",
        "description": "Testing description",
        "priority": "high"
    }
    resp = client.post("/api/v1/tasks", json=task_payload, headers=headers)
    assert resp.status_code == 200 or resp.status_code == 201
    assert resp.json()["title"] == "New Test Task"

def test_task_crud_lifecycle(client):
    # Setup user and token
    client.post("/api/v1/auth/register", json={"email": "crud@ex.com", "password": "pass"})
    token = client.post("/api/v1/auth/login", json={"email": "crud@ex.com", "password": "pass"}).json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create
    create_resp = client.post("/api/v1/tasks", json={"title": "Delete Me"}, headers=headers)
    task_id = create_resp.json()["id"]

    # Update
    update_resp = client.put(f"/api/v1/tasks/{task_id}", json={"completed": True}, headers=headers)
    assert update_resp.status_code in [200, 204]

    # Delete
    del_resp = client.delete(f"/api/v1/tasks/{task_id}", headers=headers)
    assert del_resp.status_code in [200, 204]

    # Verify gone
    get_resp = client.get(f"/api/v1/tasks/{task_id}", headers=headers)
    assert get_resp.status_code == 404
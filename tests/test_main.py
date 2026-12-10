
def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Task Management API is running"
    }


def test_invalid_priority(client):
    response = client.get("/tasks?priority=Urgent")

    assert response.status_code == 422


def test_task_not_found(client):
    response = client.get("/tasks/99999")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Task not found"
    }


def test_create_task(client):
    task_data = {
        "title": "Learn Pytest",
        "description": "Write automated tests",
        "completed": False,
        "priority": "High"
    }

    response = client.post("/tasks", json=task_data)

    assert response.status_code == 200
    assert response.json()["title"] == "Learn Pytest"
    assert response.json()["priority"] == "High"


def test_update_task(client):
    task_data = {
        "title": "Learn FastAPI",
        "description": "Practice PUT endpoint",
        "completed": False,
        "priority": "Medium"
    }

    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]

    updated_data = {
        "title": "Master FastAPI",
        "description": "Practice PUT endpoint",
        "completed": True,
        "priority": "High"
    }

    response = client.put(
        f"/tasks/{task_id}",
        json=updated_data
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Master FastAPI"
    assert response.json()["completed"] is True


def test_patch_task(client):
    task_data = {
        "title": "Learn Python",
        "description": "Practice FastAPI",
        "completed": False,
        "priority": "Medium"
    }

    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]

    updated_data = {
        "completed": True
    }

    response = client.patch(
        f"/tasks/{task_id}",
        json=updated_data
    )

    assert response.status_code == 200
    assert response.json()["completed"] is True
    assert response.json()["title"] == "Learn Python"
    assert response.json()["priority"] == "Medium"


def test_delete_task(client):
    task_data = {
        "title": "Delete this task",
        "description": "Testing DELETE endpoint",
        "completed": False,
        "priority": "Low"
    }

    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Task deleted successfully"
    }

    get_response = client.get(f"/tasks/{task_id}")

    assert get_response.status_code == 404

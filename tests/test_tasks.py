from src.tasks.models import TaskModel
from src.user.models import UserModel
from src.user.controller import get_password_hash


# --------------------------------------------------
# Helper: Login and get JWT
# --------------------------------------------------

def get_auth_token(client, username, password):

    response = client.post(
        "/user/login",
        data={
            "username": username,
            "password": password
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]


# --------------------------------------------------
# CREATE TASK
# --------------------------------------------------

def test_create_task(client, test_user):

    token = get_auth_token(
        client,
        "testuser",
        "testpassword"
    )

    response = client.post(
        "/tasks/create",
        json={
            "title": "Test Task",
            "description": "This is a test task",
            "is_completed": False
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Test Task"
    assert data["description"] == "This is a test task"
    assert data["is_completed"] is False
    assert data["user_id"] == test_user.id


# --------------------------------------------------
# CREATE TASK WITHOUT AUTHENTICATION
# --------------------------------------------------

def test_create_task_without_authentication(client):

    response = client.post(
        "/tasks/create",
        json={
            "title": "Unauthorized Task",
            "description": "Should not be created",
            "is_completed": False
        }
    )

    assert response.status_code == 401


# --------------------------------------------------
# GET ALL TASKS
# --------------------------------------------------

def test_get_all_tasks(client, test_user, db):

    task1 = TaskModel(
        title="Task 1",
        description="First task",
        is_completed=False,
        user_id=test_user.id
    )

    task2 = TaskModel(
        title="Task 2",
        description="Second task",
        is_completed=True,
        user_id=test_user.id
    )

    db.add_all([task1, task2])
    db.commit()

    token = get_auth_token(
        client,
        "testuser",
        "testpassword"
    )

    response = client.get(
        "/tasks/all_tasks",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2
    assert data[0]["user_id"] == test_user.id
    assert data[1]["user_id"] == test_user.id


# --------------------------------------------------
# GET TASK BY ID
# --------------------------------------------------

def test_get_task_by_id(client, test_user, db):

    task = TaskModel(
        title="Task 1",
        description="Task description",
        is_completed=False,
        user_id=test_user.id
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    token = get_auth_token(
        client,
        "testuser",
        "testpassword"
    )

    response = client.get(
        f"/tasks/get_task/{task.id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == task.id
    assert data["title"] == "Task 1"
    assert data["user_id"] == test_user.id


# --------------------------------------------------
# GET NONEXISTENT TASK
# --------------------------------------------------

def test_get_nonexistent_task(client, test_user):

    token = get_auth_token(
        client,
        "testuser",
        "testpassword"
    )

    response = client.get(
        "/tasks/get_task/999999",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "ID not found"


# --------------------------------------------------
# GET ANOTHER USER'S TASK
# --------------------------------------------------

def test_get_another_users_task(client, test_user, db):

    another_user = UserModel(
        name="Another User",
        username="anotheruser",
        hash_password=get_password_hash("anotherpassword"),
        email="another@example.com"
    )

    db.add(another_user)
    db.commit()
    db.refresh(another_user)

    task = TaskModel(
        title="Another User Task",
        description="Private task",
        is_completed=False,
        user_id=another_user.id
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    token = get_auth_token(
        client,
        "testuser",
        "testpassword"
    )

    response = client.get(
        f"/tasks/get_task/{task.id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 403

    assert response.json()["detail"] == (
        "You are not authorized to view this task"
    )


# --------------------------------------------------
# UPDATE TASK
# --------------------------------------------------

def test_update_task(client, test_user, db):

    task = TaskModel(
        title="Old Title",
        description="Old Description",
        is_completed=False,
        user_id=test_user.id
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    token = get_auth_token(
        client,
        "testuser",
        "testpassword"
    )

    response = client.put(
        f"/tasks/update_task/{task.id}",
        json={
            "title": "Updated Title",
            "description": "Updated Description",
            "is_completed": True
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == task.id
    assert data["title"] == "Updated Title"
    assert data["description"] == "Updated Description"
    assert data["is_completed"] is True
    assert data["user_id"] == test_user.id


# --------------------------------------------------
# UPDATE ANOTHER USER'S TASK
# --------------------------------------------------

def test_update_another_users_task(client, test_user, db):

    another_user = UserModel(
        name="Another User",
        username="anotheruser",
        hash_password=get_password_hash("anotherpassword"),
        email="another@example.com"
    )

    db.add(another_user)
    db.commit()
    db.refresh(another_user)

    task = TaskModel(
        title="Another Task",
        description="Private task",
        is_completed=False,
        user_id=another_user.id
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    token = get_auth_token(
        client,
        "testuser",
        "testpassword"
    )

    response = client.put(
        f"/tasks/update_task/{task.id}",
        json={
            "title": "Hacked Title",
            "description": "Should not update",
            "is_completed": True
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 403

    assert response.json()["detail"] == (
        "You are not authorized to update this task"
    )


# --------------------------------------------------
# DELETE TASK
# --------------------------------------------------

def test_delete_task(client, test_user, db):

    task = TaskModel(
        title="Task To Delete",
        description="Delete me",
        is_completed=False,
        user_id=test_user.id
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    task_id = task.id

    token = get_auth_token(
        client,
        "testuser",
        "testpassword"
    )

    response = client.delete(
        f"/tasks/delete_task/{task_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 204

    deleted_task = (
        db.query(TaskModel)
        .filter(TaskModel.id == task_id)
        .first()
    )

    assert deleted_task is None


# --------------------------------------------------
# DELETE ANOTHER USER'S TASK
# --------------------------------------------------

def test_delete_another_users_task(client, test_user, db):

    another_user = UserModel(
        name="Another User",
        username="anotheruser",
        hash_password=get_password_hash("anotherpassword"),
        email="another@example.com"
    )

    db.add(another_user)
    db.commit()
    db.refresh(another_user)

    task = TaskModel(
        title="Another User Task",
        description="Should not delete",
        is_completed=False,
        user_id=another_user.id
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    task_id = task.id

    token = get_auth_token(
        client,
        "testuser",
        "testpassword"
    )

    response = client.delete(
        f"/tasks/delete_task/{task_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 403

    assert response.json()["detail"] == (
        "You are not authorized to delete this task"
    )

    # Verify task still exists
    existing_task = (
        db.query(TaskModel)
        .filter(TaskModel.id == task_id)
        .first()
    )

    assert existing_task is not None
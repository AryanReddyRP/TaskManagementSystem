import os
import requests

BASE_URL = os.getenv("API_URL", "http://localhost:8000")


# --------------------------------------------------
# Authentication
# --------------------------------------------------

def register_user(name, username, password, email):

    response = requests.post(
        f"{BASE_URL}/user/register",
        json={
            "name": name,
            "username": username,
            "hash_password": password,
            "email": email
        }
    )

    return response


def login_user(username, password):

    response = requests.post(
        f"{BASE_URL}/user/login",
        data={
            "username": username,
            "password": password
        }
    )

    return response


def get_current_user(token):

    response = requests.get(
        f"{BASE_URL}/user/is-auth",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    return response


# --------------------------------------------------
# Tasks
# --------------------------------------------------

def create_task(token, title, description, is_completed=False):

    response = requests.post(
        f"{BASE_URL}/tasks/create",
        json={
            "title": title,
            "description": description,
            "is_completed": is_completed
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    return response


def get_all_tasks(token):

    response = requests.get(
        f"{BASE_URL}/tasks/all_tasks",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    return response


def get_task(token, task_id):

    response = requests.get(
        f"{BASE_URL}/tasks/get_task/{task_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    return response


def update_task(
    token,
    task_id,
    title,
    description,
    is_completed
):

    response = requests.put(
        f"{BASE_URL}/tasks/update_task/{task_id}",
        json={
            "title": title,
            "description": description,
            "is_completed": is_completed
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    return response


def delete_task(token, task_id):

    response = requests.delete(
        f"{BASE_URL}/tasks/delete_task/{task_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    return response
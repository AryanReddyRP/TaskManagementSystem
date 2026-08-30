import requests
import streamlit as st
import os

API_URL = os.getenv("API_URL", "http://localhost:8000")

from ui import (
    load_css,
    render_auth_page,
    render_sidebar,
    render_dashboard,
    render_tasks_page,
    render_create_task,
    render_edit_task,
)

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="TaskFlow",
    page_icon="✓",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# LOAD CSS
# ============================================================

load_css()


# ============================================================
# SESSION STATE
# ============================================================

if "token" not in st.session_state:
    st.session_state.token = None

if "user" not in st.session_state:
    st.session_state.user = None

if "page" not in st.session_state:
    st.session_state.page = "dashboard"

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "editing_task" not in st.session_state:
    st.session_state.editing_task = None


# ============================================================
# API HEADERS
# ============================================================

def get_headers():

    return {
        "Authorization": (
            f"Bearer {st.session_state.token}"
        )
    }


# ============================================================
# LOGOUT
# ============================================================

def logout():

    st.session_state.token = None
    st.session_state.user = None
    st.session_state.tasks = []
    st.session_state.editing_task = None
    st.session_state.page = "dashboard"

    st.query_params.clear()

    st.rerun()


# ============================================================
# GET CURRENT USER
# ============================================================

def get_current_user():

    try:

        response = requests.get(
            f"{API_URL}/user/is-auth",
            headers=get_headers(),
            timeout=10
        )

        if response.status_code == 200:
            return response.json()

        return None

    except requests.RequestException:

        return None


# ============================================================
# GET TASKS
# ============================================================

def get_tasks():

    try:

        response = requests.get(
            f"{API_URL}/tasks/all_tasks",
            headers=get_headers(),
            timeout=10
        )

        if response.status_code == 200:
            return response.json()

        if response.status_code == 401:
            logout()

        st.error(
            "Unable to load your tasks."
        )

        return []

    except requests.RequestException:

        st.error(
            "Could not connect to the FastAPI server."
        )

        return []


# ============================================================
# LOGIN
# ============================================================

def login(username, password):

    try:

        response = requests.post(
            f"{API_URL}/user/login",
            data={
                "username": username,
                "password": password
            },
            timeout=10
        )

        if response.status_code == 200:

            data = response.json()

            st.session_state.token = (
                data["access_token"]
            )

            user = get_current_user()

            if user is None:

                st.session_state.token = None

                st.error(
                    "Authentication failed."
                )

                return

            st.session_state.user = user
            st.session_state.page = "dashboard"

            st.query_params.clear()

            st.rerun()

        else:

            try:

                message = response.json().get(
                    "detail",
                    "Invalid username or password."
                )

            except Exception:

                message = (
                    "Invalid username or password."
                )

            st.error(message)

    except requests.RequestException:

        st.error(
            "Could not connect to the FastAPI server."
        )


# ============================================================
# REGISTER
# ============================================================

def register(
    name,
    username,
    email,
    password
):

    try:

        response = requests.post(
            f"{API_URL}/user/register",
            json={
                "name": name,
                "username": username,
                "email": email,
                "hash_password": password
            },
            timeout=10
        )

        if response.status_code == 201:

            st.success(
                "Account created successfully. "
                "You can now sign in."
            )

        else:

            try:

                message = response.json().get(
                    "detail",
                    "Registration failed."
                )

            except Exception:

                message = "Registration failed."

            st.error(message)

    except requests.RequestException:

        st.error(
            "Could not connect to the FastAPI server."
        )


# ============================================================
# FORGOT PASSWORD
# ============================================================

def forgot_password(email):

    try:

        response = requests.post(
            f"{API_URL}/user/forgot-password",
            json={
                "email": email
            },
            timeout=10
        )

        if response.status_code == 200:

            st.success(
                "If the email exists, a password reset "
                "link has been sent."
            )

            return True

        try:

            message = response.json().get(
                "detail",
                "Unable to process password reset request."
            )

        except Exception:

            message = (
                "Unable to process password reset request."
            )

        st.error(message)

        return False

    except requests.RequestException:

        st.error(
            "Could not connect to the FastAPI server."
        )

        return False

# ============================================================
# FORGOT PASSWORD PAGE
# ============================================================

def render_forgot_password_page():

    st.markdown(
        '<div class="auth-heading">'
        'Forgot your password?'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="auth-description">'
        'Enter your registered email address and we will '
        'send you a secure password reset link.'
        '</div>',
        unsafe_allow_html=True
    )

    email = st.text_input(
        "Email",
        placeholder="Enter your email address",
        key="forgot_password_email"
    )

    st.write("")

    if st.button(
        "Send Reset Link",
        key="send_reset_link_button",
        use_container_width=True
    ):

        if not email:

            st.warning(
                "Please enter your email address."
            )

        else:

            forgot_password(email)

    st.markdown(
        '<div class="reset-back-container">'
        '<a class="reset-back-link" '
        'href="/">'
        '← Back to Sign In'
        '</a>'
        '</div>',
        unsafe_allow_html=True
    )


# ============================================================
# CREATE TASK
# ============================================================

def create_task(
    title,
    description,
    is_completed
):

    try:

        response = requests.post(
            f"{API_URL}/tasks/create",
            headers=get_headers(),
            json={
                "title": title,
                "description": description,
                "is_completed": is_completed
            },
            timeout=10
        )

        if response.status_code == 201:

            st.success(
                "Task created successfully."
            )

            st.session_state.page = "tasks"

            st.rerun()

        elif response.status_code == 401:

            logout()

        else:

            try:

                message = response.json().get(
                    "detail",
                    "Unable to create task."
                )

            except Exception:

                message = "Unable to create task."

            st.error(message)

    except requests.RequestException:

        st.error(
            "Could not connect to the FastAPI server."
        )


# ============================================================
# UPDATE TASK
# ============================================================

def update_task(
    task_id,
    title,
    description,
    is_completed
):

    try:

        response = requests.put(
            f"{API_URL}/tasks/update_task/{task_id}",
            headers=get_headers(),
            json={
                "title": title,
                "description": description,
                "is_completed": is_completed
            },
            timeout=10
        )

        if response.status_code == 200:

            st.success(
                "Task updated successfully."
            )

            st.session_state.page = "tasks"
            st.session_state.editing_task = None

            st.rerun()

        elif response.status_code == 401:

            logout()

        else:

            try:

                message = response.json().get(
                    "detail",
                    "Unable to update task."
                )

            except Exception:

                message = "Unable to update task."

            st.error(message)

    except requests.RequestException:

        st.error(
            "Could not connect to the FastAPI server."
        )


# ============================================================
# DELETE TASK
# ============================================================

def delete_task(task_id):

    try:

        response = requests.delete(
            f"{API_URL}/tasks/delete_task/{task_id}",
            headers=get_headers(),
            timeout=10
        )

        if response.status_code == 204:

            st.success(
                "Task deleted successfully."
            )

            st.session_state.page = "tasks"

            st.rerun()

        elif response.status_code == 401:

            logout()

        else:

            try:

                message = response.json().get(
                    "detail",
                    "Unable to delete task."
                )

            except Exception:

                message = "Unable to delete task."

            st.error(message)

    except requests.RequestException:

        st.error(
            "Could not connect to the FastAPI server."
        )


# ============================================================
# PASSWORD RESET
# ============================================================

def reset_password(
    token,
    new_password
):

    try:

        response = requests.post(
            f"{API_URL}/user/reset-password",
            json={
                "token": token,
                "new_password": new_password
            },
            timeout=10
        )

        if response.status_code == 200:

            st.session_state.token = None
            st.session_state.user = None
            st.session_state.tasks = []
            st.session_state.editing_task = None
            st.session_state.page = "dashboard"

            st.query_params.clear()

            st.success(
                "Password reset successfully. "
                "You can now sign in with your new password."
            )

            st.rerun()

        else:

            try:

                message = response.json().get(
                    "detail",
                    "Unable to reset password."
                )

            except Exception:

                message = "Unable to reset password."

            st.error(message)

            return False

    except requests.RequestException:

        st.error(
            "Could not connect to the FastAPI server."
        )

        return False


# ============================================================
# RESET PASSWORD PAGE
# ============================================================

def render_reset_password_page(reset_token):

    st.markdown(
        '<div class="auth-heading">'
        'Create a new password'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="auth-description">'
        'Enter a new password for your TaskFlow account.'
        '</div>',
        unsafe_allow_html=True
    )

    new_password = st.text_input(
        "New Password",
        type="password",
        placeholder="Enter your new password",
        key="reset_new_password"
    )

    confirm_password = st.text_input(
        "Confirm Password",
        type="password",
        placeholder="Confirm your new password",
        key="reset_confirm_password"
    )

    st.write("")

    if st.button(
        "Reset Password",
        key="reset_password_button",
        use_container_width=True
    ):

        if not new_password or not confirm_password:

            st.warning(
                "Please enter your new password twice."
            )

            return

        if new_password != confirm_password:

            st.error(
                "Passwords do not match."
            )

            return

        if len(new_password) < 8:

            st.error(
                "Password must contain at least 8 characters."
            )

            return

        reset_password(
            reset_token,
            new_password
        )


# ============================================================
# PASSWORD RESET LINK DETECTION
# ============================================================

reset_token = st.query_params.get(
    "reset_token"
)

if reset_token:

    left, right = st.columns(
        [1.05, 0.95],
        gap="large"
    )

    # ========================================================
    # LEFT SIDE
    # ========================================================

    with left:

        st.markdown(
            '<div class="auth-layout">'
            '<div class="auth-brand">'
            'Task<span>Flow</span>'
            '</div>'
            '<div class="auth-tagline">'
            'Simple. Focused. Productive.'
            '</div>'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-title">'
            'Secure your account.<br>'
            '<span>Choose a new password.</span>'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-description">'
            'Create a new password to regain access '
            'to your TaskFlow account.'
            '</div>',
            unsafe_allow_html=True
        )

    # ========================================================
    # RIGHT SIDE
    # ========================================================

    with right:

        render_reset_password_page(
            reset_token
        )

    st.stop()


# ============================================================
# FORGOT PASSWORD PAGE DETECTION
# ============================================================

forgot_mode = st.query_params.get(
    "forgot"
)

if (
    st.session_state.token is None
    and forgot_mode == "1"
):

    left, right = st.columns(
        [1.05, 0.95],
        gap="large"
    )

    # ========================================================
    # LEFT SIDE
    # ========================================================

    with left:

        st.markdown(
            '<div class="auth-layout">'
            '<div class="auth-brand">'
            'Task<span>Flow</span>'
            '</div>'
            '<div class="auth-tagline">'
            'Simple. Focused. Productive.'
            '</div>'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-title">'
            'Forgot your password?<br>'
            '<span>We can help.</span>'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-description">'
            'Enter your registered email address and '
            'we will send you a secure password reset link.'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-feature">'
            '✓ &nbsp; Secure password reset'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-feature">'
            '✓ &nbsp; Reset link expires automatically'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-feature">'
            '✓ &nbsp; Your account remains protected'
            '</div>',
            unsafe_allow_html=True
        )

    # ========================================================
    # RIGHT SIDE
    # ========================================================

    with right:

        render_forgot_password_page()

    st.stop()


# ============================================================
# AUTHENTICATION SCREEN
# ============================================================

if st.session_state.token is None:

    auth_action = render_auth_page()

    if auth_action:

        if auth_action["action"] == "login":

            login(
                auth_action["username"],
                auth_action["password"]
            )

        elif auth_action["action"] == "register":

            register(
                auth_action["name"],
                auth_action["username"],
                auth_action["email"],
                auth_action["password"]
            )

    st.stop()


# ============================================================
# VERIFY AUTHENTICATED USER
# ============================================================

if st.session_state.user is None:

    user = get_current_user()

    if user is None:

        st.session_state.token = None
        st.rerun()

    st.session_state.user = user


# ============================================================
# SIDEBAR
# ============================================================

sidebar_action = render_sidebar(
    st.session_state.user
)

if sidebar_action == "logout":

    logout()


# ============================================================
# GET TASKS
# ============================================================

st.session_state.tasks = get_tasks()

tasks = st.session_state.tasks

user = st.session_state.user


# ============================================================
# DASHBOARD
# ============================================================

if st.session_state.page == "dashboard":

    render_dashboard(
        user,
        tasks
    )


# ============================================================
# MY TASKS
# ============================================================

elif st.session_state.page == "tasks":

    task_action = render_tasks_page(
        tasks
    )

    if task_action:

        if task_action["action"] == "edit":

            st.session_state.editing_task = (
                task_action["task"]
            )

            st.session_state.page = "edit"

            st.rerun()

        elif task_action["action"] == "delete":

            delete_task(
                task_action["task"]["id"]
            )


# ============================================================
# CREATE TASK
# ============================================================

elif st.session_state.page == "create":

    create_action = render_create_task()

    if create_action:

        if create_action["action"] == "create":

            create_task(
                create_action["title"],
                create_action["description"],
                create_action["is_completed"]
            )


# ============================================================
# EDIT TASK
# ============================================================

elif st.session_state.page == "edit":

    editing_task = (
        st.session_state.editing_task
    )

    if editing_task is None:

        st.session_state.page = "tasks"
        st.rerun()

    edit_action = render_edit_task(
        editing_task
    )

    if edit_action:

        if edit_action["action"] == "update":

            update_task(
                edit_action["task_id"],
                edit_action["title"],
                edit_action["description"],
                edit_action["is_completed"]
            )
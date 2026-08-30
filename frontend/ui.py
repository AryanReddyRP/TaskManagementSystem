import html
import streamlit as st


# ============================================================
# CSS
# ============================================================

def load_css():

    st.markdown(
        """
<style>

/* ============================================================
   GLOBAL
   ============================================================ */

.stApp {
    background: #f5f7fb;
    color: #172033;
}

.block-container {
    padding-top: 2.5rem !important;
    padding-bottom: 3rem !important;
    max-width: 1450px !important;
}

html,
body,
[class*="css"] {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI",
                 Roboto, Helvetica, Arial, sans-serif;
}


/* ============================================================
   SIDEBAR
   ============================================================ */

section[data-testid="stSidebar"] {
    background: #0f1929 !important;
    border-right: 1px solid #1e293b;
}

section[data-testid="stSidebar"] > div {
    background: #0f1929 !important;
}

.sidebar-brand {
    color: #ffffff;
    font-size: 30px;
    font-weight: 800;
    letter-spacing: -1px;
    margin-top: 8px;
}

.sidebar-brand span {
    color: #2563eb;
}

.sidebar-tagline {
    color: #d2dbea;
    font-size: 14px;
    margin-top: 6px;
    margin-bottom: 34px;
}

.sidebar-user {
    background: #1c2a3d;
    border: 1px solid #334155;
    border-radius: 15px;
    padding: 17px;
    margin-bottom: 28px;
}

.sidebar-user-name {
    color: #ffffff;
    font-size: 16px;
    font-weight: 700;
}

.sidebar-user-username {
    color: #aebbd0;
    font-size: 14px;
    margin-top: 5px;
}


/* ============================================================
   SIDEBAR BUTTONS
   ============================================================ */

section[data-testid="stSidebar"] .stButton {
    margin-bottom: 5px;
}

section[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    min-height: 46px;

    background: transparent !important;
    border: 1px solid transparent !important;
    border-radius: 10px !important;

    color: #e7edf7 !important;
    font-size: 15px !important;
    font-weight: 650 !important;

    text-align: left !important;

    transition: all 0.15s ease;
}

section[data-testid="stSidebar"] .stButton > button:hover {
    background: #1d2a3d !important;
    color: #ffffff !important;
    border-color: #334155 !important;
}

section[data-testid="stSidebar"] .stButton > button:focus {
    color: #ffffff !important;
    box-shadow: none !important;
}


/* ============================================================
   SIDEBAR DIVIDER
   ============================================================ */

.sidebar-divider {
    height: 1px;
    background: #334155;
    margin: 25px 0;
}


/* ============================================================
   AUTH PAGE
   ============================================================ */

.auth-layout {
    padding-top: 20px;
}

.auth-brand {
    color: #172033;
    font-size: 43px;
    font-weight: 850;
    letter-spacing: -1.8px;
}

.auth-brand span {
    color: #2563eb;
}

.auth-tagline {
    color: #68758b;
    font-size: 16px;
    margin-top: 5px;
}


/* ============================================================
   HERO
   ============================================================ */

.hero-title {
    color: #172033;
    font-size: 50px;
    line-height: 1.08;
    font-weight: 850;
    letter-spacing: -2.2px;
    margin-top: 104px;
}

.hero-title span {
    color: #2563eb;
}

.hero-description {
    color: #68758b;
    font-size: 18px;
    line-height: 1.65;
    max-width: 650px;
    margin-top: 27px;
}

.hero-feature {
    color: #34445d;
    font-size: 16px;
    font-weight: 650;
    margin-top: 24px;
}


/* ============================================================
   AUTH TABS
   ============================================================ */

.stTabs {
    margin-top: 35px;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 22px;
    border-bottom: 1px solid #e1e6ef;
}

.stTabs [data-baseweb="tab"],
.stTabs [role="tab"] {
    color: #34445d !important;
    font-size: 15px !important;
    font-weight: 650 !important;

    padding: 10px 0 13px 0 !important;

    background: transparent !important;
    opacity: 1 !important;
}

.stTabs [data-baseweb="tab"] *,
.stTabs [role="tab"] * {
    color: #34445d !important;
    opacity: 1 !important;
}

.stTabs [data-baseweb="tab"]:hover,
.stTabs [role="tab"]:hover {
    color: #2563eb !important;
    opacity: 1 !important;
}

.stTabs [data-baseweb="tab"]:hover *,
.stTabs [role="tab"]:hover * {
    color: #2563eb !important;
    opacity: 1 !important;
}

.stTabs [aria-selected="true"],
.stTabs [role="tab"][aria-selected="true"] {
    color: #172033 !important;
    opacity: 1 !important;
}

.stTabs [aria-selected="true"] *,
.stTabs [role="tab"][aria-selected="true"] * {
    color: #172033 !important;
    opacity: 1 !important;
}

.stTabs [data-baseweb="tab-highlight"] {
    background-color: #2563eb !important;
    height: 2px !important;
}


/* ============================================================
   AUTH CONTENT
   ============================================================ */

.auth-heading {
    color: #172033;
    font-size: 30px;
    font-weight: 800;
    letter-spacing: -0.6px;

    margin-top: 30px;
    margin-bottom: 5px;
}

.auth-description {
    color: #68758b;
    font-size: 15px;
    line-height: 1.5;

    margin-bottom: 26px;
}


/* ============================================================
   FORGOT PASSWORD LINK
   ============================================================ */

.forgot-password-container {
    margin-top: -2px;
    margin-bottom: 14px;
}

.forgot-password-link {
    color: #2563eb !important;
    text-decoration: none !important;
    font-size: 14px;
    font-weight: 650;
    cursor: pointer;
}

.forgot-password-link:hover {
    color: #1d4ed8 !important;
    text-decoration: underline !important;
}


/* ============================================================
   RESET PASSWORD PAGE
   ============================================================ */

.reset-back-container {
    margin-top: 18px;
}

.reset-back-link {
    color: #2563eb !important;
    text-decoration: none !important;
    font-size: 14px;
    font-weight: 650;
}

.reset-back-link:hover {
    color: #1d4ed8 !important;
    text-decoration: underline !important;
}


/* ============================================================
   INPUTS
   ============================================================ */

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stCheckbox label {
    color: #26344b !important;
    font-weight: 650 !important;
}

.stTextInput input,
.stTextArea textarea {
    color: #172033 !important;
    background: #ffffff !important;
    border-color: #cbd3df !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #2563eb !important;
    box-shadow: 0 0 0 1px #2563eb !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #98a6bb !important;
}


/* ============================================================
   BUTTONS
   ============================================================ */

.stButton > button {
    background: #2563eb !important;
    color: #ffffff !important;

    border: 1px solid #2563eb !important;
    border-radius: 9px !important;

    min-height: 44px;

    font-size: 14px !important;
    font-weight: 700 !important;

    transition: all 0.15s ease;
}

.stButton > button:hover {
    background: #1d4ed8 !important;
    color: #ffffff !important;
    border-color: #1d4ed8 !important;
}

.stButton > button:focus {
    color: #ffffff !important;

    box-shadow:
        0 0 0 2px rgba(37, 99, 235, 0.2) !important;
}

.stButton > button *,
.stButton > button p {
    color: #ffffff !important;
}


/* ============================================================
   DASHBOARD
   ============================================================ */

.page-title {
    color: #172033;

    font-size: 37px;
    font-weight: 850;

    line-height: 1.15;
    letter-spacing: -1.2px;

    margin-top: 12px;
    margin-bottom: 7px;
}

.page-subtitle {
    color: #68758b;

    font-size: 16px;

    margin-bottom: 28px;
}

.section-title {
    color: #172033;

    font-size: 27px;
    font-weight: 800;

    margin-top: 30px;
    margin-bottom: 18px;
}


/* ============================================================
   METRIC CARDS
   ============================================================ */

.metric-card {
    background: #ffffff;

    border: 1px solid #e1e6ef;
    border-radius: 15px;

    padding: 22px 24px;

    min-height: 145px;

    box-shadow:
        0 7px 20px rgba(15, 23, 42, 0.04);
}

.metric-label {
    color: #65728a;

    font-size: 14px;
    font-weight: 700;

    margin-bottom: 14px;
}

.metric-number {
    color: #172033;

    font-size: 37px;
    font-weight: 850;

    line-height: 1;
}

.metric-description {
    color: #68758b;

    font-size: 14px;

    margin-top: 15px;
}


/* ============================================================
   TASK CARDS
   ============================================================ */

.task-card {
    background: #ffffff;

    border: 1px solid #e1e6ef;
    border-radius: 15px;

    padding: 20px 22px;

    margin-bottom: 14px;

    box-shadow:
        0 6px 18px rgba(15, 23, 42, 0.035);
}

.task-title {
    color: #172033;

    font-size: 18px;
    font-weight: 750;

    margin-bottom: 7px;
}

.task-description {
    color: #68758b;

    font-size: 14px;
    line-height: 1.5;
}

.status-completed {
    display: inline-block;

    margin-top: 12px;

    padding: 6px 11px;

    border-radius: 8px;

    background: #e9f9ef;
    color: #138a4b;

    font-size: 13px;
    font-weight: 700;
}

.status-pending {
    display: inline-block;

    margin-top: 12px;

    padding: 6px 11px;

    border-radius: 8px;

    background: #fff3e2;
    color: #c96a00;

    font-size: 13px;
    font-weight: 700;
}


/* ============================================================
   ALERTS
   ============================================================ */

div[data-testid="stAlert"] {
    color: #26344b !important;
}


/* ============================================================
   MOBILE
   ============================================================ */

@media (max-width: 900px) {

    .hero-title {
        margin-top: 50px;
        font-size: 40px;
    }

    .auth-brand {
        font-size: 36px;
    }

    .page-title {
        font-size: 31px;
    }
}

</style>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# AUTH PAGE
# ============================================================

def render_auth_page():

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
            'Manage your work.<br>'
            '<span>Get things done.</span>'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-description">'
            'TaskFlow gives you a clean and focused place to '
            'organize your tasks, track your progress, and stay '
            'productive.'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-feature">'
            '✓ &nbsp; Organize your daily tasks'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-feature">'
            '✓ &nbsp; Track completed and pending work'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-feature">'
            '✓ &nbsp; Secure JWT authentication'
            '</div>',
            unsafe_allow_html=True
        )

    # ========================================================
    # RIGHT SIDE
    # ========================================================

    with right:

        login_tab, register_tab = st.tabs(
            [
                "Sign In",
                "Create Account"
            ]
        )

        # ====================================================
        # LOGIN
        # ====================================================

        with login_tab:

            st.markdown(
                '<div class="auth-heading">'
                'Welcome back'
                '</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="auth-description">'
                'Sign in to continue managing your tasks.'
                '</div>',
                unsafe_allow_html=True
            )

            username = st.text_input(
                "Username",
                placeholder="Enter your username",
                key="login_username"
            )

            password = st.text_input(
                "Password",
                placeholder="Enter your password",
                type="password",
                key="login_password"
            )

            # ------------------------------------------------
            # FORGOT PASSWORD LINK
            # ------------------------------------------------

            st.markdown(
                '<div class="forgot-password-container">'
                '<a class="forgot-password-link" '
                'href="?forgot=1">'
                'Forgot Password?'
                '</a>'
                '</div>',
                unsafe_allow_html=True
            )

            if st.button(
                "Sign In",
                key="login_button",
                use_container_width=True
            ):

                if not username or not password:

                    st.warning(
                        "Please enter username and password."
                    )

                else:

                    return {
                        "action": "login",
                        "username": username,
                        "password": password
                    }

        # ====================================================
        # REGISTER
        # ====================================================

        with register_tab:

            st.markdown(
                '<div class="auth-heading">'
                'Create your account'
                '</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="auth-description">'
                'Start organizing your work today.'
                '</div>',
                unsafe_allow_html=True
            )

            name = st.text_input(
                "Full Name",
                placeholder="Enter your full name",
                key="register_name"
            )

            username = st.text_input(
                "Username",
                placeholder="Choose a username",
                key="register_username"
            )

            email = st.text_input(
                "Email",
                placeholder="you@example.com",
                key="register_email"
            )

            password = st.text_input(
                "Password",
                placeholder="Create a password",
                type="password",
                key="register_password"
            )

            st.write("")

            if st.button(
                "Create Account",
                key="register_button",
                use_container_width=True
            ):

                if (
                    not name
                    or not username
                    or not email
                    or not password
                ):

                    st.warning(
                        "Please fill in all fields."
                    )

                else:

                    return {
                        "action": "register",
                        "name": name,
                        "username": username,
                        "email": email,
                        "password": password
                    }

    return None


# ============================================================
# SIDEBAR
# ============================================================

def render_sidebar(user):

    with st.sidebar:

        safe_name = html.escape(
            str(user.get("name", "User"))
        )

        safe_username = html.escape(
            str(user.get("username", "user"))
        )

        st.markdown(
            '<div class="sidebar-brand">'
            'Task<span>Flow</span>'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="sidebar-tagline">'
            'Stay organized. Get things done.'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="sidebar-user">'
            f'<div class="sidebar-user-name">'
            f'{safe_name}'
            f'</div>'
            f'<div class="sidebar-user-username">'
            f'@{safe_username}'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True
        )

        if st.button(
            "⌂  Dashboard",
            key="nav_dashboard",
            use_container_width=True
        ):

            st.session_state.page = "dashboard"
            st.rerun()

        if st.button(
            "☷  My Tasks",
            key="nav_tasks",
            use_container_width=True
        ):

            st.session_state.page = "tasks"
            st.rerun()

        if st.button(
            "＋  Create Task",
            key="nav_create",
            use_container_width=True
        ):

            st.session_state.page = "create"
            st.rerun()

        st.markdown(
            '<div class="sidebar-divider"></div>',
            unsafe_allow_html=True
        )

        if st.button(
            "↪  Logout",
            key="logout_button",
            use_container_width=True
        ):

            return "logout"

    return None


# ============================================================
# DASHBOARD
# ============================================================

def render_dashboard(user, tasks):

    safe_name = html.escape(
        str(user.get("name", "User"))
    )

    st.markdown(
        f'<div class="page-title">'
        f'Good to see you, {safe_name} 👋'
        f'</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">'
        "Here's an overview of your productivity."
        '</div>',
        unsafe_allow_html=True
    )

    total_tasks = len(tasks)

    completed_tasks = sum(
        1
        for task in tasks
        if task.get("is_completed", False)
    )

    pending_tasks = total_tasks - completed_tasks

    # ========================================================
    # METRICS
    # ========================================================

    col1, col2, col3 = st.columns(
        3,
        gap="medium"
    )

    with col1:

        st.markdown(
            '<div class="metric-card">'
            '<div class="metric-label">'
            'Total Tasks'
            '</div>'
            f'<div class="metric-number">'
            f'{total_tasks}'
            f'</div>'
            '<div class="metric-description">'
            'All your tasks'
            '</div>'
            '</div>',
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            '<div class="metric-card">'
            '<div class="metric-label">'
            'Completed'
            '</div>'
            f'<div class="metric-number">'
            f'{completed_tasks}'
            f'</div>'
            '<div class="metric-description">'
            'Tasks completed'
            '</div>'
            '</div>',
            unsafe_allow_html=True
        )

    with col3:

        st.markdown(
            '<div class="metric-card">'
            '<div class="metric-label">'
            'Pending'
            '</div>'
            f'<div class="metric-number">'
            f'{pending_tasks}'
            f'</div>'
            '<div class="metric-description">'
            'Tasks remaining'
            '</div>'
            '</div>',
            unsafe_allow_html=True
        )

    # ========================================================
    # RECENT TASKS
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Recent Tasks'
        '</div>',
        unsafe_allow_html=True
    )

    if not tasks:

        st.info(
            "You don't have any tasks yet."
        )

        return

    for task in tasks[:5]:

        render_task_card(
            task,
            show_actions=False
        )


# ============================================================
# TASK CARD
# ============================================================

def render_task_card(task, show_actions=True):

    title = html.escape(
        str(
            task.get(
                "title",
                "Untitled Task"
            )
        )
    )

    description = html.escape(
        str(
            task.get(
                "description",
                ""
            )
        )
    )

    completed = task.get(
        "is_completed",
        False
    )

    if completed:

        status_html = (
            '<div class="status-completed">'
            '✓ Completed'
            '</div>'
        )

    else:

        status_html = (
            '<div class="status-pending">'
            '○ Pending'
            '</div>'
        )

    st.markdown(
        f'<div class="task-card">'
        f'<div class="task-title">'
        f'{title}'
        f'</div>'
        f'<div class="task-description">'
        f'{description}'
        f'</div>'
        f'{status_html}'
        f'</div>',
        unsafe_allow_html=True
    )


# ============================================================
# MY TASKS
# ============================================================

def render_tasks_page(tasks):

    st.markdown(
        '<div class="page-title">'
        'My Tasks'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">'
        'View and manage everything on your list.'
        '</div>',
        unsafe_allow_html=True
    )

    if not tasks:

        st.info(
            "You don't have any tasks yet."
        )

        return None

    col1, col2 = st.columns(
        [2, 1],
        gap="medium"
    )

    with col1:

        search = st.text_input(
            "Search",
            placeholder="Search by task title...",
            label_visibility="collapsed",
            key="task_search"
        )

    with col2:

        status_filter = st.selectbox(
            "Status",
            [
                "All",
                "Completed",
                "Pending"
            ],
            label_visibility="collapsed",
            key="task_status_filter"
        )

    filtered_tasks = tasks

    if search:

        search_lower = search.lower()

        filtered_tasks = [
            task
            for task in filtered_tasks
            if search_lower in task.get(
                "title",
                ""
            ).lower()
        ]

    if status_filter == "Completed":

        filtered_tasks = [
            task
            for task in filtered_tasks
            if task.get(
                "is_completed",
                False
            )
        ]

    elif status_filter == "Pending":

        filtered_tasks = [
            task
            for task in filtered_tasks
            if not task.get(
                "is_completed",
                False
            )
        ]

    if not filtered_tasks:

        st.info(
            "No tasks match your search."
        )

        return None

    for task in filtered_tasks:

        col_task, col_edit, col_delete = st.columns(
            [6, 1.1, 1.1],
            gap="small"
        )

        with col_task:

            render_task_card(
                task,
                show_actions=False
            )

        with col_edit:

            if st.button(
                "Edit",
                key=f"edit_{task['id']}",
                use_container_width=True
            ):

                return {
                    "action": "edit",
                    "task": task
                }

        with col_delete:

            if st.button(
                "Delete",
                key=f"delete_{task['id']}",
                use_container_width=True
            ):

                return {
                    "action": "delete",
                    "task": task
                }

    return None


# ============================================================
# CREATE TASK
# ============================================================

def render_create_task():

    st.markdown(
        '<div class="page-title">'
        'Create Task'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Add a new task to your workflow.'
        '</div>',
        unsafe_allow_html=True
    )

    title = st.text_input(
        "Task Title",
        placeholder="Enter task title",
        key="create_title"
    )

    description = st.text_area(
        "Description",
        placeholder="Describe what needs to be done...",
        height=150,
        key="create_description"
    )

    is_completed = st.checkbox(
        "Mark as completed",
        key="create_completed"
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "Create Task",
            key="create_task_button",
            use_container_width=True
        ):

            if not title or not description:

                st.warning(
                    "Please enter a title and description."
                )

            else:

                return {
                    "action": "create",
                    "title": title,
                    "description": description,
                    "is_completed": is_completed
                }

    with col2:

        if st.button(
            "Cancel",
            key="cancel_create",
            use_container_width=True
        ):

            st.session_state.page = "dashboard"
            st.rerun()

    return None


# ============================================================
# EDIT TASK
# ============================================================

def render_edit_task(task):

    st.markdown(
        '<div class="page-title">'
        'Edit Task'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Update the details of your task.'
        '</div>',
        unsafe_allow_html=True
    )

    title = st.text_input(
        "Task Title",
        value=task.get(
            "title",
            ""
        ),
        key=f"edit_title_{task['id']}"
    )

    description = st.text_area(
        "Description",
        value=task.get(
            "description",
            ""
        ),
        height=150,
        key=f"edit_description_{task['id']}"
    )

    is_completed = st.checkbox(
        "Completed",
        value=task.get(
            "is_completed",
            False
        ),
        key=f"edit_completed_{task['id']}"
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "Save Changes",
            key=f"save_edit_{task['id']}",
            use_container_width=True
        ):

            return {
                "action": "update",
                "task_id": task["id"],
                "title": title,
                "description": description,
                "is_completed": is_completed
            }

    with col2:

        if st.button(
            "Cancel",
            key=f"cancel_edit_{task['id']}",
            use_container_width=True
        ):

            st.session_state.page = "tasks"
            st.rerun()

    return None
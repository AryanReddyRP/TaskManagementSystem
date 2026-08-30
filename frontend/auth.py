import streamlit as st

from api import login_user, get_current_user


def initialize_session():

    if "access_token" not in st.session_state:
        st.session_state.access_token = None

    if "user" not in st.session_state:
        st.session_state.user = None


def login(username, password):

    response = login_user(username, password)

    if response.status_code != 200:
        return False, response.json().get(
            "detail",
            "Login failed"
        )

    data = response.json()

    st.session_state.access_token = data["access_token"]

    user_response = get_current_user(
        st.session_state.access_token
    )

    if user_response.status_code == 200:
        st.session_state.user = user_response.json()

    return True, None


def logout():

    st.session_state.access_token = None
    st.session_state.user = None


def is_logged_in():

    return st.session_state.access_token is not None
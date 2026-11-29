import streamlit as st
import hashlib
import hmac
import time


def is_admin():
    return st.session_state.get("authenticated", False)


def login(username, password):

    time.sleep(1)

    config = st.secrets["admin"]

    entered_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        config["salt"].encode(),
        600000
    ).hex()

    valid_username = hmac.compare_digest(
        username.encode(),
        config["username"].encode()
    )

    valid_password = hmac.compare_digest(
        entered_hash,
        config["password_hash"]
    )

    if valid_username and valid_password:
        st.session_state["authenticated"] = True
        return True

    return False


def logout():

    st.session_state.clear()
    st.rerun()


def require_admin():

    if not is_admin():

        st.error(
            "Administrator access required."
        )

        st.stop()

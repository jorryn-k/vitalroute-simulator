import streamlit as st

from auth import login
from ui import LOGO


left, centre, right = st.columns([1, 2, 1])

with centre:

    if LOGO.exists():
        st.image(str(LOGO), width=120)

    st.title("Administrator Login")

    st.caption(
        "Authorised personnel only."
    )

    with st.form("admin_login_form"):

        username = st.text_input(
            "Username"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Sign In",
            type="primary",
            use_container_width=True
        )

        if submitted:

            if login(username, password):

                st.rerun()

            else:

                st.error(
                    "Incorrect username or password."
                )

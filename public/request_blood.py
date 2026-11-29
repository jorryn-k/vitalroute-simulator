import streamlit as st

from ui import PRIORITIES

from services.blood import (
    BLOOD_GROUPS,
    create_blood_request
)

from services.tracking import create_tracking_code


st.title("Request Blood")

st.caption("Simulated hospital blood request form")

st.warning(
    "Use fictional hospital information only."
)

with st.form("public_blood_form"):

    hospital = st.text_input(
        "Fictional hospital name"
    )

    group = st.selectbox(
        "Required blood group",
        BLOOD_GROUPS
    )

    units = st.number_input(
        "Units required",
        min_value=1,
        max_value=100,
        step=1
    )

    priority = st.selectbox(
        "Simulation priority",
        PRIORITIES,
        index=2
    )

    submitted = st.form_submit_button(
        "Submit Blood Request",
        type="primary"
    )

    if submitted:

        try:

            request_id = create_blood_request(
                hospital,
                group,
                int(units),
                priority
            )

            token = create_tracking_code(
                "Blood",
                request_id
            )

            st.session_state["blood_token"] = token

        except ValueError as e:
            st.error(str(e))


if "blood_token" in st.session_state:

    st.success(
        "Your blood request has been submitted."
    )

    st.write("Your private tracking code:")

    st.code(
        st.session_state["blood_token"]
    )

    st.info(
        "Save this code to check your request status."
    )

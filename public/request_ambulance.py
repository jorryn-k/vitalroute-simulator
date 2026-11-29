import streamlit as st

from ui import LOCATIONS, PRIORITIES
from services.requests import create_request
from services.tracking import create_tracking_code


st.title("Request an Ambulance")

st.caption("Simulated emergency request form")

st.warning(
    "Use fictional information only."
)

with st.form("public_ambulance_form"):

    patient = st.text_input(
        "Fictional patient name"
    )

    location = st.selectbox(
        "Emergency location",
        list(LOCATIONS)
    )

    emergency = st.selectbox(
        "Emergency type",
        [
            "Road accident",
            "Medical emergency",
            "Injury",
            "Other"
        ]
    )

    priority = st.selectbox(
        "Simulation priority",
        PRIORITIES,
        index=2
    )

    submitted = st.form_submit_button(
        "Submit Request",
        type="primary"
    )

    if submitted:

        try:

            lat, lon = LOCATIONS[location]

            request_id = create_request(
                patient,
                location,
                lat,
                lon,
                emergency,
                priority
            )

            token = create_tracking_code(
                "Ambulance",
                request_id
            )

            st.session_state[
                "ambulance_token"
            ] = token

        except ValueError as e:
            st.error(str(e))


if "ambulance_token" in st.session_state:

    st.success(
        "Your ambulance request has been submitted."
    )

    st.write("Your private tracking code:")

    st.code(
        st.session_state["ambulance_token"]
    )

    st.info(
        "Keep this code safe. You will need it "
        "to track your request."
    )

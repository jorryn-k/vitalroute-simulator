import streamlit as st

from services.ambulance import get_ambulances
from services.blood import get_blood_inventory


st.title("Welcome to VitalRoute")

st.caption("Connecting Critical Resources")

st.info(
    "This is an academic simulation. "
    "Do not use it for real emergencies "
    "or submit real patient information."
)

ambulances = get_ambulances()
inventory = get_blood_inventory()

available = sum(
    a["status"] == "Available"
    for a in ambulances
)

blood_units = sum(
    b["units"] for b in inventory
)

st.subheader("Simulated Resource Availability")

a, b = st.columns(2)

a.metric("Available Ambulances", available)
b.metric("Available Blood Units", blood_units)

st.divider()

st.subheader("How Can We Help?")

left, right = st.columns(2)

with left:

    st.subheader("Ambulance Services")

    st.write(
        "Submit a fictional emergency request "
        "for ambulance allocation."
    )

    if st.button(
        "Request Ambulance",
        use_container_width=True
    ):

        st.switch_page(
            "public/request_ambulance.py"
        )

with right:

    st.subheader("Blood Services")

    st.write(
        "Submit a simulated hospital request "
        "for blood resources."
    )

    if st.button(
        "Request Blood",
        use_container_width=True
    ):

        st.switch_page(
            "public/request_blood.py"
        )

st.divider()

st.subheader("Already Submitted a Request?")

st.write(
    "Use your private tracking code "
    "to check your request status."
)

if st.button("Track My Request"):

    st.switch_page(
        "public/track_request.py"
    )

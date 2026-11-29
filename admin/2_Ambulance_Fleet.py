import streamlit as st
import sqlite3
import pandas as pd

from ui import (
    setup_page, show_table,
    LOCATIONS, notify, show_notification
)

from services.ambulance import (
    add_ambulance,
    get_ambulances,
    update_ambulance_status
)

setup_page("Ambulance Fleet")
show_notification()

ambulances = get_ambulances()

a, b, c = st.columns(3)

a.metric("Total Ambulances", len(ambulances))

b.metric(
    "Available",
    sum(
        x["status"] == "Available"
        for x in ambulances
    )
)

c.metric(
    "Dispatched",
    sum(
        x["status"] == "Dispatched"
        for x in ambulances
    )
)

with st.expander("Register New Ambulance"):

    with st.form("ambulance_form"):

        registration = st.text_input(
            "Vehicle registration"
        )

        driver = st.text_input(
            "Fictional driver name"
        )

        location = st.selectbox(
            "Base location",
            list(LOCATIONS)
        )

        submitted = st.form_submit_button(
            "Register Ambulance"
        )

        if submitted:

            if not registration.strip() or not driver.strip():

                st.error("All fields are required.")

            else:

                lat, lon = LOCATIONS[location]

                try:

                    add_ambulance(
                        registration.strip().upper(),
                        driver.strip(),
                        location,
                        lat,
                        lon
                    )

                    notify("Ambulance registered.")

                except sqlite3.IntegrityError:

                    st.error(
                        "Registration already exists."
                    )

st.subheader("Manage Availability")

editable = {
    a["registration"]: a["id"]
    for a in ambulances
    if a["status"] != "Dispatched"
}

if editable:

    left, right = st.columns(2)

    with left:
        vehicle = st.selectbox(
            "Select ambulance",
            list(editable)
        )

    with right:
        status = st.selectbox(
            "New status",
            ["Available", "Unavailable"]
        )

    if st.button("Update Availability"):

        updated = update_ambulance_status(
            editable[vehicle],
            status
        )

        notify(
            "Availability updated."
            if updated else "Update unsuccessful.",
            updated
        )

else:
    st.info("No ambulances available for manual editing.")

st.divider()

st.subheader("Fleet Records")
show_table(ambulances)

st.subheader("Simulated Fleet Locations")

if ambulances:

    fleet = pd.DataFrame(ambulances)

    st.map(
        fleet[["latitude", "longitude"]]
    )

    st.caption(
        "Fixed simulation coordinates, not live GPS."
    )

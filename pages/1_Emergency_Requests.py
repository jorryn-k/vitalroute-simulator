import streamlit as st

from ui import (
    setup_page, show_table,
    LOCATIONS, PRIORITIES,
    notify, show_notification
)

from services.requests import (
    create_request,
    get_requests
)

setup_page("Emergency Requests")
show_notification()

st.caption("Register and monitor simulated emergencies.")

with st.form("emergency_form", clear_on_submit=True):

    st.subheader("New Emergency Request")

    left, right = st.columns(2)

    with left:

        patient = st.text_input(
            "Fictional patient name"
        )

        location = st.selectbox(
            "Emergency location",
            list(LOCATIONS)
        )

    with right:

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
            "Assigned simulation priority",
            PRIORITIES
        )

    submitted = st.form_submit_button(
        "Submit Emergency Request",
        type="primary"
    )

    if submitted:

        latitude, longitude = LOCATIONS[location]

        try:

            request_id = create_request(
                patient,
                location,
                latitude,
                longitude,
                emergency,
                priority
            )

            notify(
                f"Request #{request_id} submitted."
            )

        except ValueError as e:
            st.error(str(e))

st.divider()

st.subheader("Emergency Request Records")

status = st.selectbox(
    "Filter by status",
    [
        "All", "Pending", "Assigned",
        "In Transit", "Completed"
    ]
)

records = get_requests()

if status != "All":
    records = [
        r for r in records
        if r["status"] == status
    ]

show_table(records)

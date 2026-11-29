import streamlit as st

from ui import (
    setup_page, show_table,
    notify, show_notification
)

from services.requests import get_pending_requests

from services.ambulance import (
    get_available_ambulances
)

from services.dispatch import (
    dispatch_next,
    get_dispatch_records,
    update_dispatch_status
)

setup_page("Dispatch Centre")
show_notification()

pending = get_pending_requests()
available = get_available_ambulances()

a, b = st.columns(2)

a.metric("Pending Emergencies", len(pending))
b.metric("Available Ambulances", len(available))

st.subheader("Automatic Ambulance Allocation")

st.write(
    "Allocates the nearest available ambulance "
    "to the highest-priority pending emergency."
)

if st.button(
    "Dispatch Next Ambulance",
    type="primary",
    disabled=not pending or not available
):

    result = dispatch_next()

    if "ambulance" in result:

        notify(
            f"Request #{result['request_id']} assigned "
            f"to {result['ambulance']}. "
            f"Distance: {result['distance_km']} km."
        )

    else:
        notify(result["message"], False)

if pending and not available:
    st.warning(
        "Ambulance shortage. Requests remain pending."
    )

st.subheader("Priority Queue")
show_table(pending)

st.divider()

st.subheader("Manage Active Dispatches")

records = get_dispatch_records()

active = {
    f"Dispatch #{d['id']} - {d['registration']}": d
    for d in records
    if d["status"] != "Completed"
}

if active:

    selected = st.selectbox(
        "Select dispatch",
        list(active)
    )

    record = active[selected]

    st.write("Patient:", record["patient_name"])
    st.write("Current status:", record["status"])

    next_status = (
        "In Transit"
        if record["status"] == "Assigned"
        else "Completed"
    )

    if st.button(f"Mark as {next_status}"):

        result = update_dispatch_status(
            record["id"],
            next_status
        )

        notify(
            result,
            result == "Status updated successfully."
        )

else:
    st.info("No active dispatches.")

st.divider()

st.subheader("Dispatch History")
show_table(records)

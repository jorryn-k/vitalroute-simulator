import streamlit as st

from services.tracking import track_request


st.title("Track Your Request")

st.write(
    "Enter the private tracking code "
    "received after submitting your request."
)

with st.form("tracking_form"):

    token = st.text_input(
        "Tracking code",
        type="password"
    )

    submitted = st.form_submit_button(
        "Track Request",
        type="primary"
    )

if submitted:

    result = track_request(token)

    if result is None:

        st.error(
            "Invalid or unrecognised tracking code."
        )

    else:

        st.success("Request found.")

        st.subheader(
            result["request_type"] + " Request"
        )

        status = result["status"]

        st.metric("Current Status", status)

        if result["request_type"] == "Ambulance":

            stages = [
                "Pending",
                "Assigned",
                "In Transit",
                "Completed"
            ]

            st.write(
                "Location:", result["location"]
            )

            st.write(
                "Emergency:", result["emergency_type"]
            )

        else:

            stages = [
                "Pending",
                "Allocated",
                "Completed"
            ]

            st.write(
                "Blood group:", result["blood_group"]
            )

            st.write(
                "Units required:", result["units_required"]
            )

        progress = (
            stages.index(status) + 1
        ) / len(stages)

        st.progress(progress)

        for stage in stages:

            if stages.index(stage) <= stages.index(status):
                st.write("✓", stage)
            else:
                st.write("○", stage)

        st.write(
            "Priority:", result["priority"]
        )

        st.caption(
            "Submitted (UTC): " + result["created_at"]
        )

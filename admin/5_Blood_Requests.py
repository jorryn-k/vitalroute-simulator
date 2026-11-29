import streamlit as st

from ui import (
    setup_page, show_table,
    PRIORITIES, notify, show_notification
)

from services.blood import (
    BLOOD_GROUPS,
    create_blood_request,
    get_blood_requests,
    get_blood_allocations,
    allocate_blood,
    complete_blood_request
)

setup_page("Blood Request Centre")
show_notification()

with st.form("blood_request_form", clear_on_submit=True):

    st.subheader("New Blood Request")

    left, right = st.columns(2)

    with left:

        hospital = st.text_input(
            "Fictional hospital name"
        )

        blood_group = st.selectbox(
            "Blood group",
            BLOOD_GROUPS
        )

    with right:

        units = st.number_input(
            "Units required",
            min_value=1,
            max_value=100,
            step=1
        )

        priority = st.selectbox(
            "Assigned simulation priority",
            PRIORITIES
        )

    if st.form_submit_button(
        "Submit Blood Request",
        type="primary"
    ):

        try:

            request_id = create_blood_request(
                hospital,
                blood_group,
                int(units),
                priority
            )

            notify(
                f"Blood request #{request_id} submitted."
            )

        except ValueError as e:
            st.error(str(e))

st.divider()

requests = get_blood_requests()

pending = [
    r for r in requests
    if r["status"] == "Pending"
]

st.subheader("Automatic Blood Allocation")

st.metric("Pending Blood Requests", len(pending))

if st.button(
    "Allocate Blood",
    type="primary",
    disabled=not pending
):

    result = allocate_blood()

    if "units_allocated" in result:

        notify(
            f"{result['units_allocated']} units of "
            f"{result['blood_group']} allocated from "
            f"{result['blood_bank']} to "
            f"{result['hospital']}."
        )

    else:
        notify(result["message"], False)

st.subheader("Blood Request Records")
show_table(requests)

st.divider()

st.subheader("Complete Blood Requests")

allocated = {
    f"Request #{r['id']} - {r['hospital']}": r["id"]
    for r in requests
    if r["status"] == "Allocated"
}

if allocated:

    selected = st.selectbox(
        "Select allocated request",
        list(allocated)
    )

    if st.button("Mark as Completed"):

        updated = complete_blood_request(
            allocated[selected]
        )

        notify(
            "Blood request completed."
            if updated else "Update unsuccessful.",
            updated
        )

else:
    st.info("No allocated requests awaiting completion.")

st.divider()

st.subheader("Blood Allocation History")
show_table(get_blood_allocations())

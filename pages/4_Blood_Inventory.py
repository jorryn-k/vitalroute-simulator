import streamlit as st
import pandas as pd

from ui import (
    setup_page, show_table,
    notify, show_notification
)

from services.blood import (
    get_blood_inventory,
    restock_blood,
    BLOOD_GROUPS
)

setup_page("Blood Inventory")
show_notification()

inventory = get_blood_inventory()

total = sum(b["units"] for b in inventory)

low = sum(
    b["units"] < 5 for b in inventory
)

banks = sorted({
    b["blood_bank"] for b in inventory
})

a, b, c = st.columns(3)

a.metric("Total Blood Units", total)
b.metric("Blood Banks", len(banks))
c.metric("Low Stock Records", low)

if low:
    st.warning(
        f"{low} inventory records contain "
        "fewer than 5 units."
    )

st.subheader("Stock by Blood Group")

if inventory:

    df = pd.DataFrame(inventory)

    st.bar_chart(
        df.groupby("blood_group")["units"].sum()
    )

st.subheader("Inventory Records")

left, right = st.columns(2)

with left:
    bank_filter = st.selectbox(
        "Blood bank",
        ["All"] + banks
    )

with right:
    group_filter = st.selectbox(
        "Blood group",
        ["All"] + BLOOD_GROUPS
    )

filtered = [
    b for b in inventory
    if (
        bank_filter == "All"
        or b["blood_bank"] == bank_filter
    )
    and (
        group_filter == "All"
        or b["blood_group"] == group_filter
    )
]

show_table(filtered)

st.divider()

st.subheader("Replenish Blood Stock")

options = {
    f"{b['blood_bank']} - {b['blood_group']}": b["id"]
    for b in inventory
}

if options:

    with st.form("restock_form"):

        selected = st.selectbox(
            "Select inventory record",
            list(options)
        )

        units = st.number_input(
            "Units to add",
            min_value=1,
            max_value=100,
            step=1
        )

        if st.form_submit_button(
            "Update Stock",
            type="primary"
        ):

            updated = restock_blood(
                options[selected],
                int(units)
            )

            notify(
                "Blood stock replenished."
                if updated else "Update unsuccessful.",
                updated
            )

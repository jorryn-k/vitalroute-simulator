import streamlit as st
import pandas as pd

from ui import setup_page, show_table

from services.ambulance import get_ambulances
from services.requests import get_requests
from services.dispatch import get_dispatch_records

from services.blood import (
    get_blood_inventory,
    get_blood_requests,
    get_blood_allocations
)

setup_page("Operations Overview")

st.caption("Connecting Critical Resources")

st.info(
    "VitalRoute is an academic emergency resource "
    "management simulation, not a real emergency service."
)

ambulances = get_ambulances()
requests = get_requests()
dispatches = get_dispatch_records()

inventory = get_blood_inventory()
blood_requests = get_blood_requests()
allocations = get_blood_allocations()

available = sum(
    a["status"] == "Available" for a in ambulances
)

pending = sum(
    r["status"] == "Pending" for r in requests
)

active = sum(
    d["status"] != "Completed" for d in dispatches
)

total_blood = sum(
    b["units"] for b in inventory
)

pending_blood = sum(
    r["status"] == "Pending" for r in blood_requests
)

st.subheader("Ambulance Operations")

a, b, c, d = st.columns(4)

a.metric("Total Fleet", len(ambulances))
b.metric("Available", available)
c.metric("Pending Requests", pending)
d.metric("Active Dispatches", active)

st.divider()

st.subheader("Blood Operations")

a, b, c, d = st.columns(4)

a.metric("Blood Units", total_blood)
b.metric("Blood Banks", len({
    b["blood_bank"] for b in inventory
}))
c.metric("Pending Requests", pending_blood)
d.metric("Allocations", len(allocations))

st.divider()

left, right = st.columns(2)

with left:

    st.subheader("Fleet Availability")

    if ambulances:
        fleet = pd.DataFrame(ambulances)
        st.bar_chart(
            fleet["status"].value_counts()
        )

with right:

    st.subheader("Blood Stock by Group")

    if inventory:
        stock = pd.DataFrame(inventory)

        st.bar_chart(
            stock.groupby("blood_group")["units"].sum()
        )

st.divider()

st.subheader("Recent Ambulance Dispatches")
show_table(dispatches[:5])

st.subheader("Recent Blood Allocations")
show_table(allocations[:5])

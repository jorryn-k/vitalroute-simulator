import streamlit as st
import pandas as pd

from database.db import init_db
from services.ambulance import get_ambulances
from services.requests import get_requests
from services.dispatch import get_dispatch_records

st.set_page_config(
    page_title="VitalRoute",
    page_icon="🚑",
    layout="wide"
)

init_db()

st.title("VitalRoute")
st.subheader("Connecting Critical Resources")

st.info("Academic simulation using fictional data.")

ambulances = get_ambulances()
requests = get_requests()
dispatches = get_dispatch_records()

available = sum(
    a["status"] == "Available" for a in ambulances
)

pending = sum(
    r["status"] == "Pending" for r in requests
)

col1, col2, col3 = st.columns(3)

col1.metric("Available Ambulances", available)
col2.metric("Pending Requests", pending)
col3.metric("Dispatch Records", len(dispatches))

st.divider()

st.subheader("Ambulance Records")

if ambulances:
    st.dataframe(
        pd.DataFrame(ambulances),
        hide_index=True
    )
else:
    st.info("No ambulances registered.")

st.subheader("Emergency Requests")

if requests:
    st.dataframe(
        pd.DataFrame(requests),
        hide_index=True
    )
else:
    st.info("No emergency requests.")

st.subheader("Dispatch Records")

if dispatches:
    st.dataframe(
        pd.DataFrame(dispatches),
        hide_index=True
    )
else:
    st.info("No ambulances dispatched yet.")

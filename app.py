import streamlit as st
from database.db import get_connection

st.set_page_config(
    page_title="VitalRoute",
    page_icon="🚑",
    layout="wide"
)

st.title("VitalRoute")
st.subheader("Connecting Critical Resources")

st.markdown("### Emergency Ambulance Dispatch Simulation System")

st.info(
    "Academic simulation using fictional data. "
    "Not intended for real emergency dispatch."
)

try:
    conn = get_connection()
    conn.execute("SELECT 1")
    conn.close()

    st.success("Database connection successful.")

except Exception as e:
    st.error(f"Database connection failed: {e}")

st.markdown("### System Modules")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("#### Emergency Requests")
    st.write("Register and manage simulated emergencies.")

with col2:
    st.markdown("#### Ambulance Management")
    st.write("Monitor ambulance availability and status.")

with col3:
    st.markdown("#### Dispatch Monitoring")
    st.write("Monitor ambulance assignments and responses.")

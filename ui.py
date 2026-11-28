import streamlit as st
import pandas as pd

from pathlib import Path
from database.db import init_db, init_blood_db


LOCATIONS = {
    "Mulago": (0.3382, 32.5764),
    "Nakawa": (0.3325, 32.6150),
    "Nsambya": (0.3010, 32.5900),
    "Ntinda": (0.3600, 32.6100),
    "Rubaga": (0.3020, 32.5520),
    "Kawempe": (0.3850, 32.5600),
    "Wandegeya": (0.3360, 32.5700),
    "Bukoto": (0.3540, 32.6000),
    "Kabalagala": (0.2990, 32.6030)
}

PRIORITIES = [
    "Critical", "High", "Medium", "Low"
]


def setup_page(title):

    st.set_page_config(
        page_title=f"{title} | VitalRoute",
        page_icon="🚑",
        layout="wide"
    )

    init_db()
    init_blood_db()

    logo = Path(__file__).parent / "assets" / "logo.png"

    with st.sidebar:

        if logo.exists():
            st.image(str(logo), width=180)
        else:
            st.header("VitalRoute")

        st.caption("Emergency Operations Simulator")
        st.divider()

        st.caption(
            "Academic simulation. Fictional data only."
        )

    st.title(title)


def show_table(records):

    if records:
        st.dataframe(
            pd.DataFrame(records),
            hide_index=True,
            use_container_width=True
        )
    else:
        st.info("No records available.")


def notify(message, success=True):
    st.session_state["notification"] = (
        message, success
    )
    st.rerun()


def show_notification():

    if "notification" in st.session_state:

        message, success = st.session_state.pop(
            "notification"
        )

        if success:
            st.success(message)
        else:
            st.warning(message)

import streamlit as st

from ui import LOGO, WEBSITE_URL
from auth import is_admin, logout
from database.db import init_db, init_blood_db
from services.tracking import init_tracking_db
from services.demo_data import initialise_demo_data


st.set_page_config(
    page_title="VitalRoute",
    page_icon=str(LOGO) if LOGO.exists() else "VR",
    layout="wide"
)

init_db()
init_blood_db()
init_tracking_db()

initialise_demo_data()


with st.sidebar:

    if LOGO.exists():
        st.image(str(LOGO), width=180)
    else:
        st.header("VitalRoute")

    if is_admin():
        st.caption("Administrator Portal")
    else:
        st.caption("User Portal")


if is_admin():

    pages = {
        "Administration": [

            st.Page(
                "admin/overview.py",
                title="Overview",
                icon=":material/dashboard:",
                default=True
            ),

            st.Page(
                "admin/1_Emergency_Requests.py",
                title="Emergency Requests",
                icon=":material/assignment:"
            ),

            st.Page(
                "admin/2_Ambulance_Fleet.py",
                title="Ambulance Fleet",
                icon=":material/local_shipping:"
            ),

            st.Page(
                "admin/3_Dispatch_Centre.py",
                title="Dispatch Centre",
                icon=":material/route:"
            ),

            st.Page(
                "admin/4_Blood_Inventory.py",
                title="Blood Inventory",
                icon=":material/bloodtype:"
            ),

            st.Page(
                "admin/5_Blood_Requests.py",
                title="Blood Requests",
                icon=":material/medical_services:"
            )
        ]
    }

else:

    pages = {
        "Public Services": [

            st.Page(
                "public/home.py",
                title="Home",
                icon=":material/home:",
                default=True
            ),

            st.Page(
                "public/request_ambulance.py",
                title="Request Ambulance",
                icon=":material/emergency:"
            ),

            st.Page(
                "public/request_blood.py",
                title="Request Blood",
                icon=":material/bloodtype:"
            ),

            st.Page(
                "public/track_request.py",
                title="Track Request",
                icon=":material/search:"
            )
        ],

        "Administration": [

            st.Page(
                "public/login.py",
                title="Admin Login",
                icon=":material/lock:"
            )
        ]
    }


navigation = st.navigation(pages)


with st.sidebar:

    st.divider()

    if is_admin():

        if st.button(
            "Log Out",
            use_container_width=True
        ):
            logout()

    st.link_button(
        "Return to Website",
        WEBSITE_URL,
        use_container_width=True
    )

    st.caption(
        "Academic simulation. Fictional data only."
    )


navigation.run()

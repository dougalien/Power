"""Power: land for clean energy, and the power and water used by data centers.

Run locally:  streamlit run streamlit_app.py
"""
import streamlit as st

import dougalien_brand as brand

st.set_page_config(page_title="Power", page_icon=brand.page_icon("⚡"), layout="centered")
brand.apply_branding()

page = st.navigation([
    st.Page("land.py", title="How much land?", icon="⚡", default=True),
    st.Page("data_centers.py", title="Data centers: power and water", icon="💧"),
])
page.run()

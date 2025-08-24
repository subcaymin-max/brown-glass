import streamlit as st
import pandas as pd
from src.storage import ensure_db
from src.utils import SITES

st.set_page_config(page_title="Listings Consistency Agent", page_icon="🧭", layout="wide")
ensure_db()

st.title("Listings Consistency Agent")
st.write("Use the sidebar to open **Dashboard**, **Client Manager**, or **XPath Manager**.")

st.divider()
st.subheader("Quick Links")
cols = st.columns(3)
with cols[0]:
    st.page_link("pages/01_📊_Dashboard.py", label="📊 Dashboard")
with cols[1]:
    st.page_link("pages/02_👤_Client_Manager.py", label="👤 Client Manager")
with cols[2]:
    st.page_link("pages/03_🧭_XPath_Manager.py", label="🧭 XPath Manager")

st.divider()
st.caption("This build uses pure-Python XPath (elementpath + html5lib). No lxml wheels required.")

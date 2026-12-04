"""Entry point KosMate. Jalankan: streamlit run app.py"""
import streamlit as st

st.set_page_config(page_title="KosMate", page_icon="🏠", layout="wide")

home = st.Page("pages/home.py", title="Home", icon="🏠", default=True)
search = st.Page("pages/search.py", title="Explore / Search", icon="🔎")

nav = st.navigation([home, search])

st.sidebar.caption("KosMate - prototipe tugas DDP1")
st.sidebar.info("Semua listing adalah DATA DEMO, bukan kos sungguhan.")

nav.run()

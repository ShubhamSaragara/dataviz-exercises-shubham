import streamlit as st

st.set_page_config(
    page_title="Superstore Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

monitor = st.Page(
    "overview.py",
    title="Sales Overview",
    icon="📈",
    default=True
)

diagnose = st.Page(
    "products.py",
    title="Product Analysis",
    icon="🔍"
)

navigation = st.navigation([monitor, diagnose])

navigation.run()

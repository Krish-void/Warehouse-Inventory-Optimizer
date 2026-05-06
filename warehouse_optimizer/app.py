# Smart Warehouse Inventory Optimization System
# Main Streamlit Application Entry Point
# Run: streamlit run app.py

import sys
import os

# Add parent directory so imports work correctly
sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st

# ── Page Configuration ──────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Smart Warehouse Optimizer",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ──────────────────────────────────────────────────────────────────
st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# ── Sidebar Navigation ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏭 Smart Warehouse")
    st.markdown("**Inventory Optimization System**")
    st.divider()

    if "page" not in st.session_state:
        st.session_state.page = "🏠 Dashboard"

    if st.button("🏠 Dashboard", use_container_width=True):
        st.session_state.page = "🏠 Dashboard"
    if st.button("📋 Inventory", use_container_width=True):
        st.session_state.page = "📋 Inventory"
    if st.button("🚀 Optimization", use_container_width=True):
        st.session_state.page = "🚀 Optimization"
    if st.button("📊 Analytics", use_container_width=True):
        st.session_state.page = "📊 Analytics"

    page = st.session_state.page

    st.divider()
    st.caption("Smart Warehouse Management System")

# ── Page Routing ────────────────────────────────────────────────────────────────
if page == "🏠 Dashboard":
    from modules.dashboard import render
    render()

elif page == "📋 Inventory":
    from modules.inventory import render
    render()

elif page == "🚀 Optimization":
    from modules.optimization import render
    render()

elif page == "📊 Analytics":
    from modules.analytics import render
    render()

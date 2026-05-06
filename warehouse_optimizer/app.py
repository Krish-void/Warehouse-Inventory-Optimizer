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

# ── Sidebar Navigation ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏭 Smart Warehouse")
    st.markdown("**Inventory Optimization System**")
    st.divider()

    page = st.radio(
        "Navigate",
        [
            "🏠 Dashboard",
            "📋 Inventory",
            "🔍 Binary Search",
            "⚡ Sorting",
            "🚀 Optimization",
            "📊 Analytics",
            "🏔️ Heap & Priority Queue",
            "📚 Algorithm Explanations",
        ],
        label_visibility="collapsed",
    )

    st.divider()
    st.markdown("**📐 Algorithms Used**")
    st.markdown("""
- 🔍 Binary Search `O(log n)`
- ⚡ Quick Sort `O(n log n)`
- 🔀 Merge Sort `O(n log n)`
- 🎒 Knapsack DP `O(n·W)`
- 🏪 Greedy `O(n log n)`
- 🏔️ Heap/PQ `O(log n)`
""")
    st.divider()
    st.caption("DAA Mini Project — Smart Warehouse")

# ── Page Routing ────────────────────────────────────────────────────────────────
if page == "🏠 Dashboard":
    from pages.dashboard import render
    render()

elif page == "📋 Inventory":
    from pages.inventory import render
    render()

elif page == "🔍 Binary Search":
    from pages.search import render
    render()

elif page == "⚡ Sorting":
    from pages.sorting_page import render
    render()

elif page == "🚀 Optimization":
    from pages.optimization import render
    render()

elif page == "📊 Analytics":
    from pages.analytics import render
    render()

elif page == "🏔️ Heap & Priority Queue":
    from pages.heap_page import render
    render()

elif page == "📚 Algorithm Explanations":
    from pages.algorithm_explanations import render
    render()

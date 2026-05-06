# Search Page — Binary Search vs Linear Search Demo
import streamlit as st
import time
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from utils.data_manager import load_products
from algorithms.binary_search import (
    binary_search_by_id, binary_search_by_name,
    linear_search, get_search_complexity
)


def render():
    st.title("🔍 Binary Search Module")
    st.markdown("**Fast product lookup using Binary Search — O(log n)**")
    st.divider()

    products = load_products()
    if not products:
        st.warning("No products loaded.")
        return

    complexity = get_search_complexity()

    # ── Complexity Info ─────────────────────────────────────────────────────────
    with st.expander("📚 Algorithm Overview — Binary Search", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### 🔵 Binary Search")
            st.code("""
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid        # Found!
        elif arr[mid] < target:
            low = mid + 1     # Search right half
        else:
            high = mid - 1    # Search left half
    return -1  # Not found
""", language="python")
            c = complexity["binary"]
            st.markdown(f"""
| Metric | Value |
|--------|-------|
| **Time (Avg)** | `{c['time']}` |
| **Time (Best)** | `{c['best']}` |
| **Time (Worst)** | `{c['worst']}` |
| **Space** | `{c['space']}` |
""")
        with col2:
            st.markdown("### 🔴 Linear Search (Comparison)")
            st.code("""
def linear_search(arr, target):
    for i, item in enumerate(arr):
        if item == target:
            return i   # Found!
    return -1  # Not found
""", language="python")
            c2 = complexity["linear"]
            st.markdown(f"""
| Metric | Value |
|--------|-------|
| **Time (Avg)** | `{c2['time']}` |
| **Time (Best)** | `{c2['best']}` |
| **Time (Worst)** | `{c2['worst']}` |
| **Space** | `{c2['space']}` |
""")

    # ── Search Interface ────────────────────────────────────────────────────────
    st.subheader("🔎 Search Products")
    search_col1, search_col2 = st.columns([2, 1])
    with search_col1:
        search_term = st.text_input("Enter Product ID or Name", placeholder="e.g. P001 or Samsung")
    with search_col2:
        search_by = st.radio("Search by", ["Product ID", "Product Name"], horizontal=True)

    if st.button("🚀 Run Search", type="primary") and search_term:
        n = len(products)
        st.divider()

        # Run binary search
        t0 = time.perf_counter()
        if search_by == "Product ID":
            result_bin, steps = binary_search_by_id(products, search_term.strip().upper())
        else:
            result_bin, steps = binary_search_by_name(products, search_term.strip())
        t1 = time.perf_counter()
        bin_time_us = (t1 - t0) * 1_000_000

        # Run linear search for comparison
        field = "product_id" if search_by == "Product ID" else "product_name"
        t2 = time.perf_counter()
        result_lin, lin_steps = linear_search(products, search_term.strip(), field)
        t3 = time.perf_counter()
        lin_time_us = (t3 - t2) * 1_000_000

        # ── Result ──────────────────────────────────────────────────────────────
        if result_bin:
            st.success(f"✅ Product Found!")
            rc1, rc2, rc3, rc4 = st.columns(4)
            with rc1:
                st.metric("🔵 Binary Steps", len(steps))
            with rc2:
                st.metric("🔴 Linear Steps", lin_steps)
            with rc3:
                st.metric("📉 Steps Saved", lin_steps - len(steps))
            with rc4:
                st.metric("📐 Max Possible Binary Steps", f"~{len(str(n)) + 3}")

            st.subheader("📄 Product Details")
            detail_df = pd.DataFrame([result_bin])
            st.dataframe(detail_df, use_container_width=True, hide_index=True)
        else:
            st.error(f"❌ Product not found for '{search_term}'")

        # ── Step-by-Step Trace ──────────────────────────────────────────────────
        st.subheader("🪜 Binary Search — Step-by-Step Execution")
        if steps:
            steps_df = pd.DataFrame(steps)
            steps_df.columns = ["Step", "Low", "High", "Mid", "Mid Value", "Target", "Action", "Result"]

            def highlight_result(val):
                if val == "Found!":
                    return "background-color: #d5f5e3; color: #1e8449; font-weight: bold"
                return ""

            styled_steps = steps_df.style.map(highlight_result, subset=["Result"])
            st.dataframe(styled_steps, use_container_width=True, hide_index=True)

        # ── Comparison Chart ────────────────────────────────────────────────────
        st.subheader("📊 Binary vs Linear Search — Steps Comparison")
        sizes = list(range(5, n + 1, max(1, n // 20))) + [n]
        import math
        bin_steps_curve = [math.ceil(math.log2(s + 1)) for s in sizes]
        lin_steps_curve = sizes

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=sizes, y=lin_steps_curve, name="Linear O(n)",
                                 line=dict(color="#e74c3c", width=2), mode="lines"))
        fig.add_trace(go.Scatter(x=sizes, y=bin_steps_curve, name="Binary O(log n)",
                                 line=dict(color="#2980b9", width=2), mode="lines"))
        fig.add_vline(x=n, line_dash="dash", line_color="gray",
                      annotation_text=f"n={n} products")
        fig.add_trace(go.Scatter(x=[n], y=[len(steps)], mode="markers+text",
                                 marker=dict(size=12, color="#2980b9"),
                                 text=[f"Binary: {len(steps)} steps"],
                                 textposition="top right", name="Your Binary Search"))
        fig.add_trace(go.Scatter(x=[n], y=[lin_steps], mode="markers+text",
                                 marker=dict(size=12, color="#e74c3c"),
                                 text=[f"Linear: {lin_steps} steps"],
                                 textposition="top left", name="Your Linear Search"))
        fig.update_layout(title="Search Steps Required as Dataset Grows",
                          xaxis_title="Number of Products (n)",
                          yaxis_title="Steps Required", height=400)
        st.plotly_chart(fig, use_container_width=True)

        # ── Why Binary Search? ──────────────────────────────────────────────────
        st.info(f"""
**Real-World Impact:** With {n} products, binary search took **{len(steps)} steps** vs linear's **{lin_steps} steps**.
At 1,000 products, binary = ~10 steps vs linear = 1,000 steps.
At 1,000,000 products, binary = ~20 steps vs linear = 1,000,000 steps.
This is the power of **O(log n)** — Amazon's product catalog has 350M+ items; without binary/tree search, every lookup would be impossible.
""")

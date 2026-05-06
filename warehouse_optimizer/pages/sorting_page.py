# Sorting Module — Quick Sort & Merge Sort Demo
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from utils.data_manager import load_products
from algorithms.sorting import sort_products, get_sort_complexity


def render():
    st.title("⚡ Sorting Module")
    st.markdown("**Product sorting using Quick Sort and Merge Sort**")
    st.divider()

    products = load_products()
    if not products:
        st.warning("No products loaded.")
        return

    complexity = get_sort_complexity()

    # ── Controls ────────────────────────────────────────────────────────────────
    st.subheader("⚙️ Sorting Configuration")
    ctrl1, ctrl2, ctrl3 = st.columns(3)
    with ctrl1:
        algo = st.selectbox("Algorithm", ["Quick Sort", "Merge Sort"])
    with ctrl2:
        sort_by = st.selectbox("Sort By", ["value", "weight", "quantity", "demand", "product_name"])
    with ctrl3:
        order = st.radio("Order", ["Descending", "Ascending"], horizontal=True)

    algo_key = "quick_sort" if algo == "Quick Sort" else "merge_sort"

    if st.button("🚀 Run Sort", type="primary"):
        sorted_products, steps = sort_products(
            products, sort_by=sort_by, algorithm=algo_key,
            order=order.lower()
        )

        st.divider()

        # ── Stats ────────────────────────────────────────────────────────────────
        stat1, stat2, stat3 = st.columns(3)
        with stat1:
            st.metric("📦 Products Sorted", len(sorted_products))
        with stat2:
            st.metric("🔄 Sort Operations", len(steps))
        with stat3:
            c = complexity[algo_key]
            st.metric("⏱️ Time Complexity", c["time_avg"])

        # ── Sorted Results ───────────────────────────────────────────────────────
        st.subheader(f"📋 Sorted Results — {algo} by {sort_by} ({order})")
        df = pd.DataFrame(sorted_products)

        def color_demand(val):
            colors = {"High": "background-color: #fde8e8; color: #c0392b",
                      "Medium": "background-color: #fef9e7; color: #d68910",
                      "Low": "background-color: #e9f7ef; color: #1e8449"}
            return colors.get(val, "")

        display_cols = ["product_id", "product_name", "category", "weight", "value", "quantity", "demand_level"]
        styled = df[display_cols].style.map(color_demand, subset=["demand_level"])
        st.dataframe(styled, use_container_width=True, hide_index=True, height=350)

        # ── Sort Steps ───────────────────────────────────────────────────────────
        with st.expander(f"🪜 Sort Steps Log ({len(steps)} operations)", expanded=False):
            if steps:
                steps_df = pd.DataFrame(steps)
                st.dataframe(steps_df, use_container_width=True, hide_index=True, height=300)

        # ── Visualization ────────────────────────────────────────────────────────
        st.subheader(f"📊 Sorted Values — {sort_by}")
        field_map = {
            "value": "value", "weight": "weight", "quantity": "quantity",
            "demand": "demand_level", "product_name": "product_name"
        }
        plot_field = field_map[sort_by]
        df_plot = df.copy()
        df_plot["rank"] = range(1, len(df_plot) + 1)
        df_plot["short_name"] = df_plot["product_name"].str[:15]

        if sort_by in ["value", "weight", "quantity"]:
            df_plot[plot_field] = pd.to_numeric(df_plot[plot_field])
            fig = px.bar(df_plot, x="rank", y=plot_field, color="demand_level",
                         hover_name="product_name",
                         color_discrete_map={"High": "#e74c3c", "Medium": "#f39c12", "Low": "#2ecc71"},
                         labels={"rank": "Sorted Rank", plot_field: sort_by.capitalize()})
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.dataframe(df_plot[["rank", "product_name", "demand_level", "category"]],
                         use_container_width=True, hide_index=True)

    # ── Algorithm Comparison ─────────────────────────────────────────────────────
    st.divider()
    st.subheader("📚 Quick Sort vs Merge Sort — Comparison")
    comp_col1, comp_col2 = st.columns(2)

    with comp_col1:
        st.markdown("### ⚡ Quick Sort")
        qc = complexity["quick_sort"]
        st.code("""
def quick_sort(arr, low, high):
    if low < high:
        pivot_idx = partition(arr, low, high)
        quick_sort(arr, low, pivot_idx - 1)   # Left
        quick_sort(arr, pivot_idx + 1, high)  # Right

def partition(arr, low, high):
    pivot = arr[high]  # Last element as pivot
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i + 1
""", language="python")
        st.markdown(f"""
| Property | Value |
|----------|-------|
| **Average** | `{qc['time_avg']}` |
| **Worst** | `{qc['time_worst']}` |
| **Space** | `{qc['space']}` |
| **Stable** | `{"Yes" if qc['stable'] else "No"}` |
| **In-place** | `{"Yes" if qc['in_place'] else "No"}` |
""")

    with comp_col2:
        st.markdown("### 🔀 Merge Sort")
        mc = complexity["merge_sort"]
        st.code("""
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]
""", language="python")
        st.markdown(f"""
| Property | Value |
|----------|-------|
| **Average** | `{mc['time_avg']}` |
| **Worst** | `{mc['time_worst']}` |
| **Space** | `{mc['space']}` |
| **Stable** | `{"Yes" if mc['stable'] else "No"}` |
| **In-place** | `{"Yes" if mc['in_place'] else "No"}` |
""")

    # ── Complexity Growth Chart ──────────────────────────────────────────────────
    st.subheader("📈 Complexity Growth — All Sorting Algorithms")
    import math
    ns = list(range(1, 201, 5))
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=ns, y=[n * math.log2(n + 1) for n in ns], name="O(n log n) — Quick/Merge",
                               line=dict(color="#2980b9", width=3)))
    fig2.add_trace(go.Scatter(x=ns, y=[n ** 2 for n in ns], name="O(n²) — Bubble/Selection",
                               line=dict(color="#e74c3c", width=2, dash="dash")))
    fig2.add_trace(go.Scatter(x=ns, y=ns, name="O(n) — Best Case",
                               line=dict(color="#2ecc71", width=2, dash="dot")))
    fig2.update_layout(title="Sorting Algorithm Complexity Comparison",
                        xaxis_title="Input Size (n)", yaxis_title="Operations",
                        height=400, legend=dict(orientation="h", yanchor="bottom", y=1.02))
    st.plotly_chart(fig2, use_container_width=True)

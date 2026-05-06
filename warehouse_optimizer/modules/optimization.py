# Optimization Page — Knapsack (Truck Loading) + Greedy (Storage Allocation)
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from utils.data_manager import load_products
from algorithms.knapsack import knapsack_01, get_knapsack_complexity
from algorithms.greedy import greedy_storage_allocation, get_greedy_complexity, SHELF_ZONES


def render():
    st.title("🚀 Optimization Module")
    st.divider()

    tab1, tab2 = st.tabs(["📦 Knapsack — Truck Loading", "🏪 Greedy — Storage Allocation"])

    products = load_products()
    if not products:
        st.warning("No products loaded.")
        return

    # ── TAB 1: Knapsack ─────────────────────────────────────────────────────────
    with tab1:
        st.subheader("📦 0/1 Knapsack — Truck Loading Optimization")
        st.markdown(
            "Maximize the total value of products loaded into a delivery truck, "
            "subject to a weight constraint. Uses **Dynamic Programming**."
        )

        knapsack_info = get_knapsack_complexity()

        with st.expander("📚 Algorithm Overview — 0/1 Knapsack DP", expanded=False):
            st.code("""
def knapsack_01(products, capacity):
    n = len(products)
    W = int(capacity * 100)  # Scale to avoid floats
    dp = [[0] * (W+1) for _ in range(n+1)]

    for i in range(1, n+1):
        weight_i = products[i-1].weight * 100
        value_i  = products[i-1].value
        for w in range(W+1):
            dp[i][w] = dp[i-1][w]  # Don't take item i
            if weight_i <= w:
                dp[i][w] = max(dp[i][w],
                    dp[i-1][w - weight_i] + value_i)  # Take item i

    # Backtrack to find selected items
    selected = backtrack(dp, products, n, W)
    return selected, dp[n][W]
""", language="python")
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"""
| Metric | Value |
|--------|-------|
| **Time** | `{knapsack_info['time']}` |
| **Space** | `{knapsack_info['space']}` |
""")
            with col2:
                st.info(knapsack_info["vs_brute_force"])

        # Truck capacity slider
        col_a, col_b = st.columns([2, 1])
        with col_a:
            capacity = st.slider("🚚 Truck Weight Capacity (kg)", min_value=5.0, max_value=200.0, value=50.0, step=0.5)
        with col_b:
            st.metric("Max Possible Weight", f"{sum(float(p['weight']) for p in products):.1f} kg")

        if st.button("🚀 Optimize Truck Loading", type="primary"):
            with st.spinner("Running Dynamic Programming..."):
                result = knapsack_01(products, capacity)

            st.divider()

            # Metrics
            m1, m2, m3, m4 = st.columns(4)
            with m1:
                st.metric("✅ Items Selected", f"{result['selected_count']} / {result['total_count']}")
            with m2:
                st.metric("💰 Total Value", f"${result['total_value']:,.2f}")
            with m3:
                st.metric("⚖️ Total Weight", f"{result['total_weight']:.2f} kg")
            with m4:
                st.metric("📊 Capacity Used", f"{result['utilization_pct']}%")

            # Progress bar for weight
            st.progress(min(result["utilization_pct"] / 100, 1.0),
                        text=f"Weight: {result['total_weight']:.2f} / {capacity} kg")

            # Selected products
            st.subheader("✅ Selected Products for Truck")
            if result["selected_products"]:
                sel_df = pd.DataFrame(result["selected_products"])
                display = sel_df[["product_id", "product_name", "category", "weight", "value", "demand_level"]].copy()
                display["subtotal_value"] = display["value"].astype(float)

                def color_demand(val):
                    colors = {"High": "background-color: #fde8e8", "Medium": "background-color: #fef9e7",
                              "Low": "background-color: #e9f7ef"}
                    return colors.get(val, "")

                st.dataframe(
                    display.style.map(color_demand, subset=["demand_level"]),
                    use_container_width=True, hide_index=True
                )
            else:
                st.warning("No products fit within the given capacity.")

            # Not selected
            not_selected_ids = {p["product_id"] for p in result["selected_products"]}
            left_out = [p for p in products if p["product_id"] not in not_selected_ids]
            with st.expander(f"❌ Products Left Out ({len(left_out)})", expanded=False):
                lo_df = pd.DataFrame(left_out)[["product_id", "product_name", "weight", "value"]]
                st.dataframe(lo_df, use_container_width=True, hide_index=True)

            # Visualization
            st.subheader("📊 Weight vs Value — Selected vs Not Selected")
            all_df = pd.DataFrame(products)
            all_df["value"] = pd.to_numeric(all_df["value"])
            all_df["weight"] = pd.to_numeric(all_df["weight"])
            all_df["status"] = all_df["product_id"].apply(
                lambda x: "✅ Selected" if x in not_selected_ids else "❌ Not Selected"
            )
            fig = px.scatter(all_df, x="weight", y="value", color="status",
                             hover_name="product_name", size_max=15,
                             color_discrete_map={"✅ Selected": "#2ecc71", "❌ Not Selected": "#e74c3c"},
                             labels={"weight": "Weight (kg)", "value": "Value ($)"})
            fig.add_vline(x=capacity, line_dash="dash", line_color="orange",
                          annotation_text=f"Capacity: {capacity}kg")
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)

            # DP Table Sample
            with st.expander("🧮 DP Table Sample (last items × sample capacities)", expanded=False):
                st.caption("dp[i][w] = max value using first i items with weight capacity w kg")
                if result["dp_sample"] and result["col_indices"]:
                    table_data = {}
                    for row in result["dp_sample"]:
                        table_data[row["item"]] = dict(zip(
                            [f"{c}kg" for c in result["col_indices"]], row["values"]
                        ))
                    dp_display = pd.DataFrame(table_data).T
                    st.dataframe(dp_display, use_container_width=True)

            st.info(
                f"**Real-World Context:** {knapsack_info['real_world']} "
                f"The DP table computed {result['total_count']} × {int(capacity * 100)} = "
                f"{result['total_count'] * int(capacity * 100):,} cells."
            )

    # ── TAB 2: Greedy Storage ───────────────────────────────────────────────────
    with tab2:
        st.subheader("🏪 Greedy Storage Allocation")
        st.markdown(
            "Assign products to warehouse shelf zones by greedily placing "
            "the **highest-demand products closest to the dispatch area**."
        )

        greedy_info = get_greedy_complexity()

        with st.expander("📚 Algorithm Overview — Greedy Storage", expanded=False):
            st.code("""
# Greedy Strategy: Always make the locally optimal choice
# Sort by demand score (descending) — O(n log n)
# Assign each product to closest available zone — O(n)

def greedy_storage(products, zones):
    sorted_products = sort_by_demand(products)  # O(n log n)
    for product in sorted_products:             # O(n)
        # Greedy Choice: assign to closest zone with capacity
        zone = find_closest_available_zone(zones)
        assign(product, zone)
""", language="python")
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"""
| Metric | Value |
|--------|-------|
| **Time** | `{greedy_info['time']}` |
| **Space** | `{greedy_info['space']}` |
""")
            with col2:
                st.info(greedy_info["real_world"])

        if st.button("🚀 Run Greedy Allocation", type="primary"):
            result = greedy_storage_allocation(products)

            st.divider()
            m1, m2, m3 = st.columns(3)
            with m1:
                st.metric("🔴 High Demand (Zone A/B)", result["high_demand_count"])
            with m2:
                st.metric("🟡 Medium Demand (Zone C)", result["medium_demand_count"])
            with m3:
                st.metric("🟢 Low Demand (Zone D/E)", result["low_demand_count"])

            # Zone Summary
            st.subheader("🗺️ Zone Allocation Summary")
            zone_df = pd.DataFrame([
                {
                    "Zone": z["zone"].split("—")[1].strip(),
                    "Distance": f"{z['distance_m']}m",
                    "Capacity": z["capacity"],
                    "Used": z["used"],
                    "Utilization": f"{z['utilization_pct']}%",
                    "Dominant Demand": z["dominant_demand"],
                }
                for z in result["zone_summary"]
            ])
            st.dataframe(zone_df, use_container_width=True, hide_index=True)

            # Zone Utilization Chart
            col_a, col_b = st.columns(2)
            with col_a:
                fig_util = go.Figure(go.Bar(
                    x=[z["zone"].split("—")[1].strip() for z in result["zone_summary"]],
                    y=[z["used"] for z in result["zone_summary"]],
                    marker_color=["#e74c3c", "#e67e22", "#f1c40f", "#2ecc71", "#95a5a6"],
                    text=[f"{z['used']}/{z['capacity']}" for z in result["zone_summary"]],
                    textposition="outside",
                ))
                fig_util.update_layout(title="Products per Zone", height=300,
                                        xaxis_title="Zone", yaxis_title="Products")
                st.plotly_chart(fig_util, use_container_width=True)

            with col_b:
                demand_per_zone = [z["dominant_demand"] for z in result["zone_summary"]]
                zone_names = [z["zone"].split("—")[1].strip() for z in result["zone_summary"]]
                fig_dist = px.bar(
                    x=zone_names,
                    y=[z["distance_m"] for z in result["zone_summary"]],
                    color=zone_names,
                    text=[f"{z['distance_m']}m" for z in result["zone_summary"]],
                    labels={"x": "Zone", "y": "Distance to Dispatch (m)"},
                    title="Distance to Dispatch per Zone",
                )
                fig_dist.update_layout(height=300, showlegend=False)
                st.plotly_chart(fig_dist, use_container_width=True)

            # Full Allocation Table
            st.subheader("📋 Full Allocation — All Products")
            alloc_df = pd.DataFrame(result["allocations"])[[
                "product_id", "product_name", "demand_level", "category",
                "assigned_zone", "distance_m", "trips_per_day"
            ]]
            alloc_df["assigned_zone"] = alloc_df["assigned_zone"].str.split("—").str[1].str.strip()

            def color_zone(val):
                zone_colors = {
                    "Dispatch Area": "background-color: #fde8e8",
                    "Primary Storage": "background-color: #fef5e7",
                    "Secondary Storage": "background-color: #fefde7",
                    "Deep Storage": "background-color: #e8f8e8",
                    "Archive": "background-color: #f0f0f0",
                }
                return zone_colors.get(val, "")

            st.dataframe(alloc_df.style.map(color_zone, subset=["assigned_zone"]),
                         use_container_width=True, hide_index=True)

            # Greedy Steps Log
            with st.expander("🪜 Greedy Decision Steps (first 15)", expanded=False):
                steps_sample = result["steps"][:15]
                steps_df = pd.DataFrame(steps_sample)
                st.dataframe(steps_df, use_container_width=True, hide_index=True)

            st.info(greedy_info["optimality"])

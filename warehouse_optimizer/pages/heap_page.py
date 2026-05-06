# Heap / Priority Queue Demo Page
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from utils.data_manager import load_products
from algorithms.heap_priority import (
    build_restock_heap, build_dispatch_priority_queue,
    heap_sort, get_heap_complexity
)


def render():
    st.title("🏔️ Heap & Priority Queue Module")
    st.markdown("**Real-time restock alerts and dispatch prioritization using Min/Max Heaps**")
    st.divider()

    products = load_products()
    if not products:
        st.warning("No products loaded.")
        return

    heap_info = get_heap_complexity()

    with st.expander("📚 Algorithm Overview — Heap", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Build Heap", heap_info["build_heap"])
            st.metric("Insert", heap_info["insert"])
            st.metric("Extract", heap_info["extract_min_max"])
            st.metric("Peek (min/max)", heap_info["peek"])
        with col2:
            st.markdown(f"""
**Space:** `{heap_info['space']}`

**What is a heap?**
{heap_info['description']}

**Warehouse Use:**
{heap_info['real_world']}
""")

    tab1, tab2, tab3 = st.tabs(["⚠️ Restock Alerts (Min-Heap)", "🚀 Dispatch Priority (Max-Heap)", "📊 Heap Sort"])

    # ── TAB 1: Restock Min-Heap ──────────────────────────────────────────────────
    with tab1:
        st.subheader("⚠️ Low Stock Priority Queue — Min-Heap")
        threshold = st.slider("Low stock threshold (units)", min_value=10, max_value=100, value=50)

        heap, sorted_alerts = build_restock_heap(products, threshold)

        st.metric("Products Needing Restock", heap.size(), delta=f"threshold < {threshold} units")

        if sorted_alerts:
            st.subheader(f"🚨 Restock Priority Queue (lowest stock first)")
            alert_data = []
            for i, p in enumerate(sorted_alerts):
                urgency = "🔴 CRITICAL" if int(p["quantity"]) < 15 else "🟡 Low"
                alert_data.append({
                    "Priority": i + 1,
                    "Product ID": p["product_id"],
                    "Product Name": p["product_name"],
                    "Category": p["category"],
                    "Current Stock": int(p["quantity"]),
                    "Demand": p["demand_level"],
                    "Urgency": urgency,
                })
            alert_df = pd.DataFrame(alert_data)

            def color_urgency(val):
                if "CRITICAL" in str(val):
                    return "background-color: #fde8e8; color: #c0392b; font-weight: bold"
                elif "Low" in str(val):
                    return "background-color: #fef9e7; color: #d68910"
                return ""

            st.dataframe(
                alert_df.style.map(color_urgency, subset=["Urgency"]),
                use_container_width=True, hide_index=True
            )

            # Visualization
            fig = px.bar(alert_df, x="Product Name", y="Current Stock",
                         color="Urgency",
                         color_discrete_map={"🔴 CRITICAL": "#e74c3c", "🟡 Low": "#f39c12"},
                         title="Stock Levels — Heap Priority Order")
            fig.add_hline(y=threshold, line_dash="dash", line_color="gray",
                          annotation_text=f"Threshold: {threshold}")
            fig.update_layout(height=400, xaxis_tickangle=-30)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.success(f"All products have stock >= {threshold} units. No restock needed!")

    # ── TAB 2: Dispatch Max-Heap ─────────────────────────────────────────────────
    with tab2:
        st.subheader("🚀 Dispatch Priority Queue — Max-Heap")
        st.markdown("Products sorted by dispatch priority: `priority = demand_score × value / weight`")

        heap2, sorted_dispatch = build_dispatch_priority_queue(products)
        demand_weights = {"High": 3, "Medium": 2, "Low": 1}

        dispatch_data = []
        for i, p in enumerate(sorted_dispatch[:20]):
            d = demand_weights.get(p.get("demand_level", "Low"), 1)
            v = float(p.get("value", 0))
            w = max(float(p.get("weight", 1)), 0.01)
            score = round(d * v / w, 1)
            dispatch_data.append({
                "Dispatch Rank": i + 1,
                "Product": p["product_name"][:22],
                "Category": p["category"],
                "Demand": p["demand_level"],
                "Value ($)": float(p["value"]),
                "Weight (kg)": float(p["weight"]),
                "Priority Score": score,
            })

        disp_df = pd.DataFrame(dispatch_data)

        def color_rank(val):
            if val <= 5:
                return "background-color: #fde8e8; font-weight: bold"
            elif val <= 10:
                return "background-color: #fef9e7"
            return ""

        st.dataframe(
            disp_df.style.map(color_rank, subset=["Dispatch Rank"]),
            use_container_width=True, hide_index=True
        )

        fig2 = px.bar(disp_df, x="Dispatch Rank", y="Priority Score",
                      color="Demand", hover_name="Product",
                      color_discrete_map={"High": "#e74c3c", "Medium": "#f39c12", "Low": "#2ecc71"},
                      title="Dispatch Priority Scores — Max-Heap Order")
        fig2.update_layout(height=380)
        st.plotly_chart(fig2, use_container_width=True)

    # ── TAB 3: Heap Sort ─────────────────────────────────────────────────────────
    with tab3:
        st.subheader("📊 Heap Sort Demonstration")
        sort_field = st.selectbox("Sort by", ["value", "weight", "quantity"])

        key_map = {
            "value": lambda p: float(p.get("value", 0)),
            "weight": lambda p: float(p.get("weight", 0)),
            "quantity": lambda p: int(p.get("quantity", 0)),
        }

        if st.button("▶️ Run Heap Sort", type="primary"):
            sorted_products, steps = heap_sort(products, key_map[sort_field])

            st.metric("Total Heap Operations", len(steps))

            col_a, col_b = st.columns([2, 1])
            with col_a:
                result_df = pd.DataFrame(sorted_products)[
                    ["product_id", "product_name", sort_field, "demand_level", "category"]
                ]
                result_df[sort_field] = pd.to_numeric(result_df[sort_field])
                st.dataframe(result_df, use_container_width=True, hide_index=True, height=300)
            with col_b:
                phases = [s["phase"] for s in steps]
                phase_counts = pd.Series(phases).value_counts()
                fig3 = px.pie(values=phase_counts.values, names=phase_counts.index,
                              title="Operation Breakdown", hole=0.4)
                st.plotly_chart(fig3, use_container_width=True)

            with st.expander("🪜 Step Log (first 20)", expanded=False):
                st.dataframe(pd.DataFrame(steps[:20]), use_container_width=True, hide_index=True)

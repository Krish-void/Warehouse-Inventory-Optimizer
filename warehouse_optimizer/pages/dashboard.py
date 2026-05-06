# Dashboard Page — Warehouse Overview & Analytics
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from utils.data_manager import load_products, get_statistics


def render():
    st.title("🏭 Smart Warehouse — Dashboard")
    st.markdown("**Real-time overview of your warehouse operations**")
    st.divider()

    products = load_products()
    stats = get_statistics(products)

    if not products:
        st.warning("No products found. Please check your data file.")
        return

    # ── KPI Cards ──────────────────────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📦 Total Products", stats["total_products"])
    with col2:
        st.metric("🔥 High Demand", stats["high_demand_count"],
                  delta=f"{round(stats['high_demand_count']/stats['total_products']*100)}% of catalog")
    with col3:
        st.metric("⚠️ Low Stock Alerts", stats["low_stock_count"],
                  delta="qty < 20 units", delta_color="inverse")
    with col4:
        st.metric("💰 Inventory Value", f"${stats['total_inventory_value']:,.0f}")

    st.divider()

    col5, col6, col7, col8 = st.columns(4)
    with col5:
        st.metric("🏷️ Total Units", f"{stats['total_quantity']:,}")
    with col6:
        st.metric("⚖️ Total Weight", f"{stats['total_weight_kg']:,.0f} kg")
    with col7:
        st.metric("📊 Categories", len(stats["categories"]))
    with col8:
        st.metric("💵 Avg Unit Value", f"${stats['avg_unit_value']:,.2f}")

    st.divider()

    # ── Charts ─────────────────────────────────────────────────────────────────
    df = pd.DataFrame(products)
    df["value"] = pd.to_numeric(df["value"])
    df["weight"] = pd.to_numeric(df["weight"])
    df["quantity"] = pd.to_numeric(df["quantity"])

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.subheader("📊 Products by Category")
        cat_counts = df["category"].value_counts().reset_index()
        cat_counts.columns = ["Category", "Count"]
        fig = px.bar(cat_counts, x="Category", y="Count", color="Count",
                     color_continuous_scale="Blues", text="Count")
        fig.update_traces(textposition="outside")
        fig.update_layout(showlegend=False, height=350, xaxis_tickangle=-30)
        st.plotly_chart(fig, use_container_width=True)

    with chart_col2:
        st.subheader("🔥 Demand Level Distribution")
        demand_counts = df["demand_level"].value_counts()
        fig2 = px.pie(values=demand_counts.values, names=demand_counts.index,
                      color_discrete_map={"High": "#e74c3c", "Medium": "#f39c12", "Low": "#2ecc71"},
                      hole=0.4)
        fig2.update_traces(textinfo="label+percent")
        fig2.update_layout(height=350)
        st.plotly_chart(fig2, use_container_width=True)

    chart_col3, chart_col4 = st.columns(2)

    with chart_col3:
        st.subheader("💎 Top 10 Products by Value")
        top10 = df.nlargest(10, "value")[["product_name", "value", "demand_level"]].reset_index(drop=True)
        top10["product_name"] = top10["product_name"].str[:20]
        color_map = {"High": "#e74c3c", "Medium": "#f39c12", "Low": "#2ecc71"}
        fig3 = px.bar(top10, x="value", y="product_name", orientation="h",
                      color="demand_level", color_discrete_map=color_map, text="value")
        fig3.update_traces(texttemplate="$%{text:.0f}", textposition="outside")
        fig3.update_layout(height=350, showlegend=True, yaxis_title="", xaxis_title="Value ($)")
        st.plotly_chart(fig3, use_container_width=True)

    with chart_col4:
        st.subheader("📦 Stock Quantity by Category")
        qty_by_cat = df.groupby("category")["quantity"].sum().reset_index()
        qty_by_cat.columns = ["Category", "Total Quantity"]
        fig4 = px.bar(qty_by_cat.sort_values("Total Quantity", ascending=False),
                      x="Category", y="Total Quantity", color="Total Quantity",
                      color_continuous_scale="Greens", text="Total Quantity")
        fig4.update_traces(textposition="outside")
        fig4.update_layout(height=350, showlegend=False, xaxis_tickangle=-30)
        st.plotly_chart(fig4, use_container_width=True)

    # ── Low Stock Alert Table ───────────────────────────────────────────────────
    st.subheader("⚠️ Low Stock Alerts (Quantity < 20)")
    low_stock = df[df["quantity"] < 20].sort_values("quantity")[
        ["product_id", "product_name", "category", "quantity", "demand_level"]
    ].reset_index(drop=True)

    if not low_stock.empty:
        st.dataframe(
            low_stock.style.map(
                lambda v: "color: red; font-weight: bold" if isinstance(v, (int, float)) and v < 10 else "",
                subset=["quantity"]
            ),
            use_container_width=True, hide_index=True
        )
    else:
        st.success("All products are sufficiently stocked!")

    # ── Value vs Weight Scatter ─────────────────────────────────────────────────
    st.subheader("📈 Value vs Weight Analysis")
    fig5 = px.scatter(df, x="weight", y="value", color="demand_level",
                      size="quantity", hover_name="product_name",
                      color_discrete_map={"High": "#e74c3c", "Medium": "#f39c12", "Low": "#2ecc71"},
                      labels={"weight": "Weight (kg)", "value": "Unit Value ($)"},
                      size_max=40)
    fig5.update_layout(height=400)
    st.plotly_chart(fig5, use_container_width=True)

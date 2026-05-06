# Analytics & Visualization Page
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from utils.data_manager import load_products, get_statistics


def render():
    st.title("📊 Analytics & Visualization")
    st.markdown("**Deep insights into your warehouse inventory**")
    st.divider()

    products = load_products()
    if not products:
        st.warning("No products found.")
        return

    df = pd.DataFrame(products)
    df["value"] = pd.to_numeric(df["value"])
    df["weight"] = pd.to_numeric(df["weight"])
    df["quantity"] = pd.to_numeric(df["quantity"])
    df["inventory_value"] = df["value"] * df["quantity"]
    df["value_density"] = df["value"] / df["weight"].clip(lower=0.01)

    stats = get_statistics(products)

    # ── Summary KPIs ────────────────────────────────────────────────────────────
    st.subheader("📌 Inventory Summary")
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("SKUs", stats["total_products"])
    k2.metric("Total Units", f"{stats['total_quantity']:,}")
    k3.metric("Inventory Value", f"${stats['total_inventory_value']:,.0f}")
    k4.metric("Total Weight", f"{stats['total_weight_kg']:,.0f} kg")
    k5.metric("Avg Unit Price", f"${stats['avg_unit_value']:.2f}")

    st.divider()

    # ── ROW 1 ────────────────────────────────────────────────────────────────────
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("💰 Inventory Value by Category")
        cat_val = df.groupby("category")["inventory_value"].sum().reset_index()
        cat_val.columns = ["Category", "Inventory Value"]
        cat_val = cat_val.sort_values("Inventory Value", ascending=False)
        fig = px.bar(cat_val, x="Inventory Value", y="Category", orientation="h",
                     color="Inventory Value", color_continuous_scale="Blues", text="Inventory Value")
        fig.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
        fig.update_layout(height=380, showlegend=False, yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("📦 Quantity Distribution by Category")
        cat_qty = df.groupby("category")["quantity"].sum().reset_index()
        cat_qty.columns = ["Category", "Total Units"]
        fig2 = px.pie(cat_qty, values="Total Units", names="Category",
                      hole=0.35, color_discrete_sequence=px.colors.qualitative.Set3)
        fig2.update_traces(textinfo="label+percent")
        fig2.update_layout(height=380)
        st.plotly_chart(fig2, use_container_width=True)

    # ── ROW 2 ────────────────────────────────────────────────────────────────────
    col3, col4 = st.columns(2)

    with col3:
        st.subheader("🔥 Demand Analytics by Category")
        demand_cat = df.groupby(["category", "demand_level"]).size().reset_index(name="count")
        fig3 = px.bar(demand_cat, x="category", y="count", color="demand_level",
                      color_discrete_map={"High": "#e74c3c", "Medium": "#f39c12", "Low": "#2ecc71"},
                      barmode="stack", labels={"category": "Category", "count": "Products"})
        fig3.update_layout(height=380, xaxis_tickangle=-30, legend_title="Demand")
        st.plotly_chart(fig3, use_container_width=True)

    with col4:
        st.subheader("💎 Value Density — Value per kg")
        top_density = df.nlargest(15, "value_density")[["product_name", "value_density", "category"]].copy()
        top_density["product_name"] = top_density["product_name"].str[:18]
        fig4 = px.bar(top_density, y="product_name", x="value_density", orientation="h",
                      color="category", text="value_density",
                      labels={"value_density": "Value per kg ($)", "product_name": ""})
        fig4.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
        fig4.update_layout(height=380, showlegend=True)
        st.plotly_chart(fig4, use_container_width=True)

    # ── ROW 3: Heatmap ───────────────────────────────────────────────────────────
    st.subheader("🌡️ Inventory Heatmap — Demand vs Category")
    pivot = df.pivot_table(index="demand_level", columns="category",
                            values="quantity", aggfunc="sum", fill_value=0)
    pivot = pivot.reindex(["High", "Medium", "Low"])
    fig5 = px.imshow(pivot, color_continuous_scale="YlOrRd",
                     labels=dict(x="Category", y="Demand Level", color="Total Units"),
                     text_auto=True, aspect="auto")
    fig5.update_layout(height=300)
    st.plotly_chart(fig5, use_container_width=True)

    # ── ROW 4 ────────────────────────────────────────────────────────────────────
    col5, col6 = st.columns(2)

    with col5:
        st.subheader("📈 Price Range Distribution")
        bins = [0, 50, 100, 250, 500, 1000, 5000]
        labels = ["$0-50", "$51-100", "$101-250", "$251-500", "$501-1000", "$1000+"]
        df["price_range"] = pd.cut(df["value"], bins=bins, labels=labels, right=True)
        price_dist = df["price_range"].value_counts().reset_index()
        price_dist.columns = ["Price Range", "Count"]
        price_dist["Price Range"] = pd.Categorical(price_dist["Price Range"], categories=labels, ordered=True)
        price_dist = price_dist.sort_values("Price Range")
        fig6 = px.bar(price_dist, x="Price Range", y="Count",
                      color="Count", color_continuous_scale="Purples", text="Count")
        fig6.update_traces(textposition="outside")
        fig6.update_layout(height=350, showlegend=False)
        st.plotly_chart(fig6, use_container_width=True)

    with col6:
        st.subheader("⚖️ Weight Distribution by Category")
        fig7 = px.box(df, x="category", y="weight", color="category",
                      labels={"weight": "Weight (kg)", "category": ""},
                      color_discrete_sequence=px.colors.qualitative.Pastel)
        fig7.update_layout(height=350, showlegend=False, xaxis_tickangle=-30)
        st.plotly_chart(fig7, use_container_width=True)

    # ── Stock Health ─────────────────────────────────────────────────────────────
    st.subheader("🏥 Stock Health Analysis")
    def stock_status(qty):
        if qty < 15:
            return "🔴 Critical"
        elif qty < 30:
            return "🟡 Low"
        elif qty < 80:
            return "🟢 Healthy"
        else:
            return "🔵 Overstocked"

    df["stock_status"] = df["quantity"].apply(stock_status)
    status_counts = df["stock_status"].value_counts().reset_index()
    status_counts.columns = ["Status", "Count"]
    fig8 = px.pie(status_counts, values="Count", names="Status", hole=0.4,
                  color="Status",
                  color_discrete_map={
                      "🔴 Critical": "#e74c3c", "🟡 Low": "#f39c12",
                      "🟢 Healthy": "#2ecc71", "🔵 Overstocked": "#2980b9"
                  })
    fig8.update_layout(height=350)
    col7, col8 = st.columns([1, 2])
    with col7:
        st.plotly_chart(fig8, use_container_width=True)
    with col8:
        status_table = df.groupby("stock_status").agg(
            Products=("product_name", "count"),
            Avg_Qty=("quantity", "mean"),
            Total_Value=("inventory_value", "sum")
        ).reset_index()
        status_table.columns = ["Status", "Products", "Avg Qty", "Total Value"]
        status_table["Avg Qty"] = status_table["Avg Qty"].round(1)
        status_table["Total Value"] = status_table["Total Value"].apply(lambda x: f"${x:,.0f}")
        st.dataframe(status_table, use_container_width=True, hide_index=True)

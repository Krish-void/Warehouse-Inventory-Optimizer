# Inventory Management Page — CRUD operations on warehouse products
import streamlit as st
import pandas as pd
from utils.data_manager import (
    load_products, load_dataframe, add_product,
    delete_product, update_product, generate_next_id,
    CATEGORIES, DEMAND_LEVELS
)


def render():
    st.title("📋 Product Inventory Management")
    st.markdown("Add, view, update, and delete warehouse products.")
    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs(["📦 View All", "➕ Add Product", "✏️ Update Product", "🗑️ Delete Product"])

    # ── TAB 1: View All ─────────────────────────────────────────────────────────
    with tab1:
        df = load_dataframe()

        st.subheader(f"All Products ({len(df)} items)")

        col1, col2, col3 = st.columns(3)
        with col1:
            search_term = st.text_input("🔍 Filter by name or ID", placeholder="e.g. Apple, P001")
        with col2:
            cat_filter = st.selectbox("Category", ["All"] + CATEGORIES)
        with col3:
            demand_filter = st.selectbox("Demand Level", ["All"] + DEMAND_LEVELS)

        filtered = df.copy()
        if search_term:
            mask = (
                filtered["product_name"].str.contains(search_term, case=False, na=False) |
                filtered["product_id"].str.contains(search_term, case=False, na=False)
            )
            filtered = filtered[mask]
        if cat_filter != "All":
            filtered = filtered[filtered["category"] == cat_filter]
        if demand_filter != "All":
            filtered = filtered[filtered["demand_level"] == demand_filter]

        st.info(f"Showing {len(filtered)} of {len(df)} products")

        def color_demand(val):
            colors = {"High": "background-color: #fde8e8; color: #c0392b",
                      "Medium": "background-color: #fef9e7; color: #d68910",
                      "Low": "background-color: #e9f7ef; color: #1e8449"}
            return colors.get(val, "")

        def color_qty(val):
            if isinstance(val, (int, float)) and val < 20:
                return "background-color: #fde8e8; color: #c0392b; font-weight: bold"
            return ""

        display_cols = ["product_id", "product_name", "category", "weight", "value",
                        "quantity", "demand_level", "shelf_location"]
        styled = filtered[display_cols].style.map(color_demand, subset=["demand_level"]).map(color_qty, subset=["quantity"])
        st.dataframe(styled, use_container_width=True, hide_index=True, height=400)

        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.metric("Total Units", f"{filtered['quantity'].sum():,}")
        with col_b:
            st.metric("Avg Value", f"${filtered['value'].mean():.2f}")
        with col_c:
            st.metric("Total Inventory Value", f"${(filtered['value'] * filtered['quantity']).sum():,.0f}")

    # ── TAB 2: Add Product ───────────────────────────────────────────────────────
    with tab2:
        st.subheader("➕ Add New Product")
        products = load_products()
        next_id = generate_next_id(products)

        with st.form("add_product_form"):
            col1, col2 = st.columns(2)
            with col1:
                pid = st.text_input("Product ID", value=next_id, help="Auto-generated, can be changed")
                name = st.text_input("Product Name", placeholder="e.g. Samsung Galaxy S25")
                category = st.selectbox("Category", CATEGORIES)
                weight = st.number_input("Weight (kg)", min_value=0.01, max_value=100.0, value=0.5, step=0.01)
            with col2:
                value = st.number_input("Unit Value ($)", min_value=0.01, max_value=100000.0, value=99.99, step=0.01)
                quantity = st.number_input("Quantity", min_value=1, max_value=10000, value=50)
                demand = st.selectbox("Demand Level", DEMAND_LEVELS)
                shelf = st.text_input("Shelf Location", placeholder="e.g. A1, B3")

            submitted = st.form_submit_button("Add Product", type="primary")
            if submitted:
                if not name or not shelf:
                    st.error("Product Name and Shelf Location are required.")
                else:
                    new_product = {
                        "product_id": pid.strip().upper(),
                        "product_name": name.strip(),
                        "weight": weight,
                        "value": value,
                        "quantity": quantity,
                        "demand_level": demand,
                        "category": category,
                        "shelf_location": shelf.strip().upper(),
                    }
                    ok, msg = add_product(new_product)
                    if ok:
                        st.success(f"✅ {msg}")
                        st.rerun()
                    else:
                        st.error(f"❌ {msg}")

    # ── TAB 3: Update Product ────────────────────────────────────────────────────
    with tab3:
        st.subheader("✏️ Update Existing Product")
        products = load_products()
        ids = [p["product_id"] for p in products]
        selected_id = st.selectbox("Select Product to Update", ids)
        selected = next((p for p in products if p["product_id"] == selected_id), None)

        if selected:
            with st.form("update_product_form"):
                col1, col2 = st.columns(2)
                with col1:
                    new_name = st.text_input("Product Name", value=selected["product_name"])
                    new_cat = st.selectbox("Category", CATEGORIES, index=CATEGORIES.index(selected["category"]) if selected["category"] in CATEGORIES else 0)
                    new_weight = st.number_input("Weight (kg)", value=float(selected["weight"]), min_value=0.01, step=0.01)
                with col2:
                    new_value = st.number_input("Unit Value ($)", value=float(selected["value"]), min_value=0.01, step=0.01)
                    new_qty = st.number_input("Quantity", value=int(selected["quantity"]), min_value=0)
                    new_demand = st.selectbox("Demand Level", DEMAND_LEVELS, index=DEMAND_LEVELS.index(selected["demand_level"]) if selected["demand_level"] in DEMAND_LEVELS else 0)
                    new_shelf = st.text_input("Shelf Location", value=selected["shelf_location"])

                if st.form_submit_button("Update Product", type="primary"):
                    updates = {
                        "product_name": new_name, "category": new_cat,
                        "weight": new_weight, "value": new_value,
                        "quantity": new_qty, "demand_level": new_demand,
                        "shelf_location": new_shelf.upper(),
                    }
                    ok, msg = update_product(selected_id, updates)
                    st.success(f"✅ {msg}") if ok else st.error(f"❌ {msg}")
                    if ok:
                        st.rerun()

    # ── TAB 4: Delete Product ────────────────────────────────────────────────────
    with tab4:
        st.subheader("🗑️ Delete Product")
        products = load_products()
        ids = [p["product_id"] for p in products]
        del_id = st.selectbox("Select Product to Delete", ids, key="del_select")
        del_prod = next((p for p in products if p["product_id"] == del_id), None)

        if del_prod:
            st.info(f"**{del_prod['product_name']}** — {del_prod['category']} | Qty: {del_prod['quantity']} | Value: ${del_prod['value']}")
            if st.button("🗑️ Confirm Delete", type="primary"):
                ok, msg = delete_product(del_id)
                st.success(f"✅ {msg}") if ok else st.error(f"❌ {msg}")
                if ok:
                    st.rerun()

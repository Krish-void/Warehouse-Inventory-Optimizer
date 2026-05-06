# Data Manager — handles loading, saving, and managing product inventory
import os
import csv
import pandas as pd
import streamlit as st

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "products.csv")

CATEGORIES = ["Laptops", "Mobile Phones", "Chargers", "Shoes", "Watches",
               "Headphones", "Tablets", "Clothing", "Grocery", "Accessories"]

DEMAND_LEVELS = ["High", "Medium", "Low"]

COLUMNS = ["product_id", "product_name", "weight", "value", "quantity",
           "demand_level", "category", "shelf_location"]


def load_products():
    """Load products from CSV into a list of dicts."""
    if not os.path.exists(DATA_PATH):
        return []
    df = pd.read_csv(DATA_PATH)
    # Ensure numeric columns are correct types
    df["weight"] = pd.to_numeric(df["weight"], errors="coerce").fillna(0)
    df["value"] = pd.to_numeric(df["value"], errors="coerce").fillna(0)
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0).astype(int)
    return df.to_dict(orient="records")


def load_dataframe():
    """Load products as a pandas DataFrame."""
    if not os.path.exists(DATA_PATH):
        return pd.DataFrame(columns=COLUMNS)
    df = pd.read_csv(DATA_PATH)
    df["weight"] = pd.to_numeric(df["weight"], errors="coerce").fillna(0)
    df["value"] = pd.to_numeric(df["value"], errors="coerce").fillna(0)
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0).astype(int)
    return df


def save_products(products_list):
    """Save a list of dicts back to CSV."""
    df = pd.DataFrame(products_list, columns=COLUMNS)
    df.to_csv(DATA_PATH, index=False)


def save_dataframe(df):
    """Save a DataFrame directly to CSV."""
    df[COLUMNS].to_csv(DATA_PATH, index=False)


def add_product(product_dict):
    """Add a new product. Returns (success, message)."""
    products = load_products()
    existing_ids = {p["product_id"] for p in products}
    if product_dict["product_id"] in existing_ids:
        return False, f"Product ID '{product_dict['product_id']}' already exists."
    products.append(product_dict)
    save_products(products)
    return True, f"Product '{product_dict['product_name']}' added successfully."


def delete_product(product_id):
    """Delete a product by ID. Returns (success, message)."""
    products = load_products()
    new_list = [p for p in products if p["product_id"] != product_id]
    if len(new_list) == len(products):
        return False, f"Product ID '{product_id}' not found."
    save_products(new_list)
    return True, f"Product '{product_id}' deleted successfully."


def update_product(product_id, updates):
    """Update fields of a product. Returns (success, message)."""
    products = load_products()
    for i, p in enumerate(products):
        if p["product_id"] == product_id:
            products[i].update(updates)
            save_products(products)
            return True, f"Product '{product_id}' updated."
    return False, f"Product '{product_id}' not found."


def get_statistics(products):
    """Compute dashboard statistics."""
    if not products:
        return {}
    total = len(products)
    total_qty = sum(int(p.get("quantity", 0)) for p in products)
    total_value = sum(float(p.get("value", 0)) * int(p.get("quantity", 0)) for p in products)
    total_weight = sum(float(p.get("weight", 0)) * int(p.get("quantity", 0)) for p in products)
    high_demand = sum(1 for p in products if p.get("demand_level") == "High")
    low_stock = sum(1 for p in products if int(p.get("quantity", 0)) < 20)
    categories = {}
    for p in products:
        cat = p.get("category", "Other")
        categories[cat] = categories.get(cat, 0) + 1

    avg_value = total_value / total_qty if total_qty > 0 else 0

    return {
        "total_products": total,
        "total_quantity": total_qty,
        "total_inventory_value": round(total_value, 2),
        "total_weight_kg": round(total_weight, 2),
        "high_demand_count": high_demand,
        "low_stock_count": low_stock,
        "categories": categories,
        "avg_unit_value": round(avg_value, 2),
    }


def generate_next_id(products):
    """Generate the next sequential product ID."""
    ids = []
    for p in products:
        pid = p.get("product_id", "P000")
        try:
            ids.append(int(pid[1:]))
        except ValueError:
            pass
    next_num = max(ids, default=0) + 1
    return f"P{next_num:03d}"

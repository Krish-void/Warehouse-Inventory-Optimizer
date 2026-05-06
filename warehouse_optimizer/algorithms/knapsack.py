# 0/1 Knapsack Dynamic Programming Algorithm
# Time Complexity: O(n * W) | Space Complexity: O(n * W)
# Real-world use: Truck/container loading optimization in logistics

def knapsack_01(products, capacity_kg):
    """
    Solve the 0/1 Knapsack problem using dynamic programming.

    Args:
        products: list of dicts with 'weight', 'value', 'product_name', 'product_id'
        capacity_kg: max weight capacity of the truck/container

    Returns:
        dict with selected items, total value, total weight, dp_table, and selected indices
    """
    # Convert weight to integer units (multiply by 100 to handle decimals)
    scale = 100
    W = int(capacity_kg * scale)

    n = len(products)
    weights = [int(float(p["weight"]) * scale) for p in products]
    values = [float(p["value"]) for p in products]

    # Build DP table
    # dp[i][w] = max value using first i items with capacity w
    dp = [[0.0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(W + 1):
            # Don't take item i
            dp[i][w] = dp[i - 1][w]
            # Take item i if it fits
            if weights[i - 1] <= w:
                take_val = dp[i - 1][w - weights[i - 1]] + values[i - 1]
                if take_val > dp[i][w]:
                    dp[i][w] = take_val

    # Backtrack to find selected items
    selected_indices = []
    w = W
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_indices.append(i - 1)
            w -= weights[i - 1]

    selected_indices.reverse()
    selected_products = [products[i] for i in selected_indices]

    total_value = sum(float(p["value"]) for p in selected_products)
    total_weight = sum(float(p["weight"]) for p in selected_products)

    # Build a sample of the DP table for display (last 10 items, sample columns)
    sample_dp = []
    display_rows = min(n + 1, 11)
    sample_cols = min(W + 1, 21)
    col_step = max(1, (W + 1) // 20)
    col_indices = list(range(0, W + 1, col_step))[:20]

    for i in range(max(0, n - 9), n + 1):
        row = {
            "item": f"P{i:02d}" if i > 0 else "∅",
            "values": [round(dp[i][c], 2) for c in col_indices],
        }
        sample_dp.append(row)

    return {
        "selected_products": selected_products,
        "total_value": round(total_value, 2),
        "total_weight": round(total_weight, 4),
        "capacity": capacity_kg,
        "utilization_pct": round((total_weight / capacity_kg) * 100, 1) if capacity_kg > 0 else 0,
        "selected_count": len(selected_products),
        "total_count": n,
        "dp_sample": sample_dp,
        "col_indices": [round(c / scale, 2) for c in col_indices],
        "optimal_value": round(dp[n][W], 2),
    }


def get_knapsack_complexity():
    return {
        "time": "O(n × W)",
        "space": "O(n × W)",
        "best": "O(n × W)",
        "worst": "O(n × W)",
        "description": (
            "Dynamic Programming builds a 2D table where dp[i][w] = max value "
            "achievable using first i items with weight capacity w. "
            "Each cell is computed in O(1) time."
        ),
        "real_world": (
            "Used by Amazon and FedEx for truck loading: given a truck with weight limit, "
            "select products to maximize total value/revenue while staying within capacity."
        ),
        "vs_brute_force": "Brute force is O(2ⁿ). DP reduces this to polynomial time.",
    }

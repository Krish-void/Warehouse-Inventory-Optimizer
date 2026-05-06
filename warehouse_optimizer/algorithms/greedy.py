# Greedy Algorithm Module — Storage Optimization
# Time Complexity: O(n log n) | Space Complexity: O(n)
# Strategy: Place high-demand products closest to dispatch area (shelf zones A→E)

SHELF_ZONES = {
    "Zone A — Dispatch Area": {"distance_m": 5, "priority": 1, "capacity": 10, "description": "Nearest to exit. Fast-moving items."},
    "Zone B — Primary Storage": {"distance_m": 15, "priority": 2, "capacity": 12, "description": "High-demand overflow and medium-demand."},
    "Zone C — Secondary Storage": {"distance_m": 30, "priority": 3, "capacity": 12, "description": "Medium-demand products."},
    "Zone D — Deep Storage": {"distance_m": 50, "priority": 4, "capacity": 10, "description": "Low-demand and bulk items."},
    "Zone E — Archive": {"distance_m": 70, "priority": 5, "capacity": 6, "description": "Very low-demand / seasonal items."},
}

DEMAND_SCORE = {"High": 100, "Medium": 50, "Low": 10}


def greedy_storage_allocation(products):
    """
    Greedy algorithm: allocate shelf zones by maximizing demand-weighted proximity.

    Strategy:
    - Sort products by demand score descending (greedy choice)
    - Assign to closest available zone
    - Track travel distance savings vs random placement

    Returns: allocation results with zone assignments and metrics.
    """
    # Greedy choice: always pick the highest-demand unassigned product
    scored = sorted(
        products,
        key=lambda p: (DEMAND_SCORE.get(p.get("demand_level", "Low"), 0), float(p.get("value", 0))),
        reverse=True,
    )

    zone_names = list(SHELF_ZONES.keys())
    zone_capacity = {z: SHELF_ZONES[z]["capacity"] for z in zone_names}
    zone_used = {z: 0 for z in zone_names}

    allocations = []
    steps = []
    step_num = 1

    for product in scored:
        demand = product.get("demand_level", "Low")
        score = DEMAND_SCORE.get(demand, 10)

        # Greedy: assign to closest zone with remaining capacity
        assigned_zone = None
        for zone in zone_names:
            if zone_used[zone] < zone_capacity[zone]:
                assigned_zone = zone
                break

        if assigned_zone is None:
            assigned_zone = zone_names[-1]  # fallback to last zone

        zone_used[assigned_zone] += 1
        distance = SHELF_ZONES[assigned_zone]["distance_m"]

        allocations.append({
            "product_id": product.get("product_id", ""),
            "product_name": product.get("product_name", ""),
            "demand_level": demand,
            "category": product.get("category", ""),
            "assigned_zone": assigned_zone,
            "distance_m": distance,
            "demand_score": score,
            "trips_per_day": score // 10,
            "daily_travel_m": distance * (score // 10),
        })

        steps.append({
            "step": step_num,
            "product": product.get("product_name", ""),
            "demand": demand,
            "score": score,
            "zone": assigned_zone,
            "distance": distance,
            "reason": f"Demand={demand} → assigned to {assigned_zone} ({distance}m from dispatch)",
        })
        step_num += 1

    # Compare with random (worst-case) placement
    random_total_travel = sum(
        SHELF_ZONES["Zone E — Archive"]["distance_m"] * a["trips_per_day"]
        for a in allocations
        if a["demand_level"] == "High"
    )
    optimized_total_travel = sum(a["daily_travel_m"] for a in allocations)

    zone_summary = []
    for zone in zone_names:
        items_in_zone = [a for a in allocations if a["assigned_zone"] == zone]
        zone_summary.append({
            "zone": zone,
            "distance_m": SHELF_ZONES[zone]["distance_m"],
            "capacity": zone_capacity[zone],
            "used": zone_used[zone],
            "utilization_pct": round((zone_used[zone] / zone_capacity[zone]) * 100, 1),
            "products": items_in_zone,
            "dominant_demand": _dominant_demand(items_in_zone),
        })

    return {
        "allocations": allocations,
        "steps": steps,
        "zone_summary": zone_summary,
        "optimized_travel_m": optimized_total_travel,
        "high_demand_count": sum(1 for a in allocations if a["demand_level"] == "High"),
        "medium_demand_count": sum(1 for a in allocations if a["demand_level"] == "Medium"),
        "low_demand_count": sum(1 for a in allocations if a["demand_level"] == "Low"),
    }


def _dominant_demand(items):
    if not items:
        return "Empty"
    counts = {"High": 0, "Medium": 0, "Low": 0}
    for item in items:
        d = item.get("demand_level", "Low")
        counts[d] = counts.get(d, 0) + 1
    return max(counts, key=counts.get)


def get_greedy_complexity():
    return {
        "time": "O(n log n)",
        "space": "O(n)",
        "description": (
            "Sort products by demand score O(n log n), then assign greedily O(n). "
            "The greedy choice is always placing the highest-demand item in the closest available zone."
        ),
        "optimality": (
            "Greedy gives a locally optimal solution at each step. "
            "For storage allocation, this produces a globally optimal result because "
            "demand scores are independent — assigning one product doesn't affect the demand score of another."
        ),
        "real_world": (
            "Amazon warehouses use this principle: fast-moving SKUs (high demand) are stored "
            "at pick stations closest to packing, reducing picker travel time by up to 40%."
        ),
    }

# Binary Search Algorithm Module
# Time Complexity: O(log n) | Space Complexity: O(1)

def binary_search_by_id(products_list, target_id):
    """
    Perform binary search on a sorted list of products by product_id.
    Returns: (index, steps_log) where index is -1 if not found.
    """
    # Sort by product_id first
    sorted_products = sorted(products_list, key=lambda x: x["product_id"])
    ids = [p["product_id"] for p in sorted_products]

    low, high = 0, len(ids) - 1
    steps = []
    step_num = 1

    while low <= high:
        mid = (low + high) // 2
        steps.append({
            "step": step_num,
            "low": low,
            "high": high,
            "mid": mid,
            "mid_value": ids[mid],
            "target": target_id,
            "action": f"Checking index {mid} → '{ids[mid]}'",
            "result": "Found!" if ids[mid] == target_id else ("Go Right →" if ids[mid] < target_id else "← Go Left"),
        })
        if ids[mid] == target_id:
            return sorted_products[mid], steps
        elif ids[mid] < target_id:
            low = mid + 1
        else:
            high = mid - 1
        step_num += 1

    return None, steps


def binary_search_by_name(products_list, target_name):
    """
    Perform binary search on a sorted list of products by product_name.
    Case-insensitive search.
    Returns: (product, steps_log)
    """
    sorted_products = sorted(products_list, key=lambda x: x["product_name"].lower())
    names = [p["product_name"].lower() for p in sorted_products]
    target = target_name.lower()

    low, high = 0, len(names) - 1
    steps = []
    step_num = 1

    while low <= high:
        mid = (low + high) // 2
        steps.append({
            "step": step_num,
            "low": low,
            "high": high,
            "mid": mid,
            "mid_value": names[mid],
            "target": target,
            "action": f"Checking index {mid} → '{names[mid]}'",
            "result": "Found!" if names[mid] == target else ("Go Right →" if names[mid] < target else "← Go Left"),
        })
        if names[mid] == target:
            return sorted_products[mid], steps
        elif names[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
        step_num += 1

    return None, steps


def linear_search(products_list, target, field="product_id"):
    """
    Linear search for comparison with binary search.
    Returns: (product, steps_count)
    """
    steps = 0
    for p in products_list:
        steps += 1
        val = p.get(field, "")
        if isinstance(val, str) and val.lower() == target.lower():
            return p, steps
        elif val == target:
            return p, steps
    return None, steps


def get_search_complexity():
    """Return complexity info for display."""
    return {
        "binary": {
            "time": "O(log n)",
            "space": "O(1)",
            "best": "O(1)",
            "worst": "O(log n)",
            "avg": "O(log n)",
            "note": "Requires sorted array. Halves search space each step.",
        },
        "linear": {
            "time": "O(n)",
            "space": "O(1)",
            "best": "O(1)",
            "worst": "O(n)",
            "avg": "O(n/2)",
            "note": "Works on unsorted data. Checks every element.",
        },
    }

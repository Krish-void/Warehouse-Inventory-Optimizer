# Sorting Algorithms Module
# Implements Quick Sort and Merge Sort for warehouse product management

def quick_sort(arr, key_func, steps=None, low=None, high=None):
    """
    Quick Sort implementation with step tracking.
    Time: O(n log n) average, O(n²) worst | Space: O(log n)
    """
    if steps is None:
        steps = []
        arr = list(arr)
        low = 0
        high = len(arr) - 1

    if low < high:
        pivot_idx, steps = _partition(arr, key_func, low, high, steps)
        quick_sort(arr, key_func, steps, low, pivot_idx - 1)
        quick_sort(arr, key_func, steps, pivot_idx + 1, high)

    return arr, steps


def _partition(arr, key_func, low, high, steps):
    """Partition helper for quick sort using last element as pivot."""
    pivot = key_func(arr[high])
    i = low - 1

    for j in range(low, high):
        if key_func(arr[j]) <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            steps.append({
                "action": "swap",
                "indices": (i, j),
                "pivot_val": pivot,
                "description": f"Swapped index {i} and {j} (pivot={pivot:.2f})",
            })

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    steps.append({
        "action": "place_pivot",
        "indices": (i + 1, high),
        "pivot_val": pivot,
        "description": f"Placed pivot {pivot:.2f} at position {i + 1}",
    })
    return i + 1, steps


def merge_sort(arr, key_func):
    """
    Merge Sort implementation.
    Time: O(n log n) all cases | Space: O(n)
    Returns sorted array and merge steps.
    """
    steps = []
    result = _merge_sort_helper(list(arr), key_func, steps)
    return result, steps


def _merge_sort_helper(arr, key_func, steps):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = _merge_sort_helper(arr[:mid], key_func, steps)
    right = _merge_sort_helper(arr[mid:], key_func, steps)
    merged = _merge(left, right, key_func, steps)
    return merged


def _merge(left, right, key_func, steps):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if key_func(left[i]) <= key_func(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    steps.append({
        "action": "merge",
        "left_size": len(left),
        "right_size": len(right),
        "result_size": len(result),
        "description": f"Merged {len(left)} + {len(right)} → {len(result)} elements",
    })
    return result


def sort_products(products, sort_by="value", algorithm="quick_sort", order="descending"):
    """
    Sort products using the selected algorithm and field.
    Returns: (sorted_products, steps, stats)
    """
    field_map = {
        "value": lambda p: float(p.get("value", 0)),
        "weight": lambda p: float(p.get("weight", 0)),
        "demand": lambda p: {"High": 3, "Medium": 2, "Low": 1}.get(p.get("demand_level", "Low"), 0),
        "quantity": lambda p: int(p.get("quantity", 0)),
        "product_name": lambda p: p.get("product_name", "").lower(),
    }

    key_func = field_map.get(sort_by, field_map["value"])

    if algorithm == "quick_sort":
        sorted_arr, steps = quick_sort(list(products), key_func)
    else:
        sorted_arr, steps = merge_sort(list(products), key_func)

    if order == "descending":
        sorted_arr = list(reversed(sorted_arr))

    return sorted_arr, steps


def get_sort_complexity():
    return {
        "quick_sort": {
            "time_avg": "O(n log n)",
            "time_worst": "O(n²)",
            "time_best": "O(n log n)",
            "space": "O(log n)",
            "stable": False,
            "in_place": True,
            "description": "Divide and conquer using a pivot element. Extremely fast in practice.",
            "use_case": "Sorting large product inventories where average performance matters.",
        },
        "merge_sort": {
            "time_avg": "O(n log n)",
            "time_worst": "O(n log n)",
            "time_best": "O(n log n)",
            "space": "O(n)",
            "stable": True,
            "in_place": False,
            "description": "Divide array into halves, sort each, then merge. Guaranteed O(n log n).",
            "use_case": "Sorting product records where stable sort and consistent performance are required.",
        },
    }

# Heap / Priority Queue Module
# Time Complexity: O(n log n) build, O(log n) insert/extract | Space: O(n)
# Use case: Real-time restock alerts and dispatch prioritization

import heapq


class WarehouseMinHeap:
    """
    Min-heap for low-stock alert management.
    Products with fewest units rise to the top (critical restock needed).
    """

    def __init__(self):
        self._heap = []  # (quantity, product_id, product)
        self._counter = 0  # tie-breaker

    def push(self, product):
        qty = int(product.get("quantity", 0))
        entry = (qty, self._counter, product)
        heapq.heappush(self._heap, entry)
        self._counter += 1

    def pop(self):
        if self._heap:
            qty, _, product = heapq.heappop(self._heap)
            return product
        return None

    def peek(self):
        if self._heap:
            return self._heap[0][2]
        return None

    def size(self):
        return len(self._heap)

    def is_empty(self):
        return len(self._heap) == 0

    def to_sorted_list(self):
        """Return all products sorted by quantity ascending (lowest stock first)."""
        return [item[2] for item in sorted(self._heap, key=lambda x: x[0])]


class WarehouseMaxHeap:
    """
    Max-heap (simulated via negation) for dispatch prioritization.
    Products with highest demand/value rise to the top.
    """

    def __init__(self):
        self._heap = []
        self._counter = 0

    def push(self, product, priority_score):
        entry = (-priority_score, self._counter, product)
        heapq.heappush(self._heap, entry)
        self._counter += 1

    def pop(self):
        if self._heap:
            _, _, product = heapq.heappop(self._heap)
            return product
        return None

    def peek(self):
        if self._heap:
            return self._heap[0][2]
        return None

    def size(self):
        return len(self._heap)

    def to_sorted_list(self):
        """Return all products sorted by priority descending."""
        return [item[2] for item in sorted(self._heap, key=lambda x: x[0])]


def build_restock_heap(products, threshold=50):
    """
    Build a min-heap of products that need restocking (quantity < threshold).
    Returns heap and list of critical items.
    """
    heap = WarehouseMinHeap()
    critical = []

    for p in products:
        qty = int(p.get("quantity", 0))
        if qty < threshold:
            heap.push(p)
            critical.append(p)

    return heap, heap.to_sorted_list()


def build_dispatch_priority_queue(products):
    """
    Build a max-heap prioritizing products for dispatch.
    Priority score = demand_weight * value / weight
    """
    demand_weights = {"High": 3, "Medium": 2, "Low": 1}
    heap = WarehouseMaxHeap()

    for p in products:
        d = demand_weights.get(p.get("demand_level", "Low"), 1)
        v = float(p.get("value", 0))
        w = max(float(p.get("weight", 1)), 0.01)
        score = d * (v / w)
        heap.push(p, score)

    return heap, heap.to_sorted_list()


def heap_sort(products, key_func):
    """
    Heap sort using Python's heapq.
    Time: O(n log n) | Space: O(n)
    """
    steps = []
    indexed = [(key_func(p), i, p) for i, p in enumerate(products)]
    heapq.heapify(indexed)
    steps.append({"phase": "heapify", "description": f"Built heap from {len(indexed)} elements — O(n)"})

    result = []
    while indexed:
        val, _, product = heapq.heappop(indexed)
        result.append(product)
        steps.append({
            "phase": "extract",
            "description": f"Extracted min value={val:.2f} → '{product.get('product_name', '')}'",
        })

    return result, steps


def get_heap_complexity():
    return {
        "build_heap": "O(n)",
        "insert": "O(log n)",
        "extract_min_max": "O(log n)",
        "peek": "O(1)",
        "heap_sort": "O(n log n)",
        "space": "O(n)",
        "description": (
            "A heap is a complete binary tree satisfying the heap property. "
            "Min-heap: parent ≤ children. Max-heap: parent ≥ children. "
            "Used for priority queues where we always need the min or max efficiently."
        ),
        "real_world": (
            "Warehouse management systems use priority queues to schedule restock orders "
            "by urgency (lowest stock = highest priority), and to sequence dispatch orders "
            "by customer priority or SLA deadline."
        ),
    }

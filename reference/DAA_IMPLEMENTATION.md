# 🛠️ DAA Implementation Details

This document explains how each algorithm is implemented in the **Smart Warehouse Inventory Optimization System** with code snippets and complexity analysis.

---

## 1. Binary Search (Search Module)
Used for fast product lookup by ID or name in the sorted inventory.

**Code Snippet:**
```python
def binary_search(arr, target, key=lambda x: x):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        mid_val = key(arr[mid])
        if mid_val == target:
            return mid
        elif mid_val < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```
- **Complexity:** $O(\log n)$
- **Real-world Application:** Finding a specific SKU in a database of thousands of products.

---

## 2. Quick Sort (Sorting Module)
Used for sorting inventory by value, weight, or quantity.

**Code Snippet:**
```python
def quick_sort(arr, low, high, key=lambda x: x):
    if low < high:
        p = partition(arr, low, high, key)
        quick_sort(arr, low, p - 1, key)
        quick_sort(arr, p + 1, high, key)

def partition(arr, low, high, key):
    pivot = key(arr[high])
    i = low - 1
    for j in range(low, high):
        if key(arr[j]) <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1
```
- **Complexity:** $O(n \log n)$ (Average)
- **Real-world Application:** Sorting high-priority orders for immediate dispatch.

---

## 3. 0/1 Knapsack (Optimization Module)
Used for truck loading optimization to maximize value within weight constraints.

**Code Snippet:**
```python
def knapsack_01(weights, values, W):
    n = len(weights)
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(W + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w-weights[i-1]] + values[i-1])
            else:
                dp[i][w] = dp[i-1][w]
    return dp[n][W]
```
- **Complexity:** $O(n \times W)$
- **Real-world Application:** Maximizing revenue per truck delivery.

---

## 4. Greedy Algorithm (Storage Module)
Used for assigning products to warehouse zones based on demand level.

**Code Snippet:**
```python
def greedy_allocation(products, zones):
    # Sort by demand score (High to Low)
    sorted_products = sorted(products, key=lambda p: p.demand_score, reverse=True)
    allocations = {}
    for p in sorted_products:
        # Assign to closest available zone
        for zone in zones:
            if zone.has_space():
                zone.add(p)
                allocations[p.id] = zone.id
                break
    return allocations
```
- **Complexity:** $O(n \log n)$
- **Real-world Application:** Reducing picker travel time by placing high-demand items in "Golden Zones".

---

## 5. Heap / Priority Queue
Used for managing restock alerts and dispatch priorities.

**Code Snippet:**
```python
import heapq

# Min-Heap for Low Stock Alerts
heap = []
for p in products:
    heapq.heappush(heap, (p.quantity, p.name))

# Get product with lowest quantity
lowest_stock = heapq.heappop(heap)
```
- **Complexity:** $O(\log n)$ for insert/extract.
- **Real-world Application:** Real-time prioritization of critical inventory tasks.

---
*Created for DAA Project Documentation.*

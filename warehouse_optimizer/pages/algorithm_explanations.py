# Algorithm Explanations Page — Educational DAA Showcase
import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import math


def render():
    st.title("📚 Algorithm Explanations — DAA Showcase")
    st.markdown("**Comprehensive educational reference for all algorithms used in this system**")
    st.divider()

    algo = st.selectbox("Select Algorithm to Explore", [
        "1. Binary Search",
        "2. Quick Sort",
        "3. Merge Sort",
        "4. 0/1 Knapsack (Dynamic Programming)",
        "5. Greedy Algorithm",
        "6. Heap / Priority Queue",
        "7. Algorithm Complexity Comparison",
    ])

    st.divider()

    if "Binary Search" in algo:
        _binary_search()
    elif "Quick Sort" in algo:
        _quick_sort()
    elif "Merge Sort" in algo:
        _merge_sort()
    elif "Knapsack" in algo:
        _knapsack()
    elif "Greedy" in algo:
        _greedy()
    elif "Heap" in algo:
        _heap()
    elif "Comparison" in algo:
        _comparison()


def _binary_search():
    st.header("🔍 Binary Search")
    col1, col2, col3 = st.columns(3)
    col1.metric("Time Complexity", "O(log n)")
    col2.metric("Space Complexity", "O(1)")
    col3.metric("Type", "Divide & Conquer")

    st.subheader("🎯 Core Idea")
    st.markdown("""
Binary Search works on a **sorted array** by repeatedly halving the search space:
1. Compare the target with the **middle element**
2. If equal → **found!**
3. If target > mid → search **right half**
4. If target < mid → search **left half**
5. Repeat until found or search space is empty

**Key requirement:** The array MUST be sorted first.
""")

    st.subheader("💻 Implementation")
    st.code("""
def binary_search(arr, target):
    \"\"\"Time: O(log n) | Space: O(1)\"\"\"
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2      # Find middle

        if arr[mid] == target:
            return mid               # ✅ Found at index mid
        elif arr[mid] < target:
            low = mid + 1            # 🔺 Search right half
        else:
            high = mid - 1           # 🔻 Search left half

    return -1  # ❌ Not found
""", language="python")

    st.subheader("🔢 Step-by-Step Example")
    arr = [8, 14, 23, 35, 41, 52, 67, 78, 89, 95]
    target = 52
    st.markdown(f"**Array:** {arr} | **Target:** {target}")
    data = [
        [1, 0, 9, 4, 52, "arr[4]=41 < 52 → Go Right"],
        [2, 5, 9, 7, 78, "arr[7]=78 > 52 → Go Left"],
        [3, 5, 6, 5, 52, "arr[5]=52 == 52 → ✅ FOUND!"],
    ]
    df = pd.DataFrame(data, columns=["Step", "Low", "High", "Mid", "arr[Mid]", "Decision"])
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.subheader("🌍 Warehouse Use Case")
    st.success(
        "**Product Lookup:** The warehouse has 50,000+ SKUs sorted by product ID. "
        "Binary search finds any product in at most **log₂(50,000) ≈ 16 comparisons**, "
        "vs 50,000 comparisons with linear search."
    )

    st.subheader("📊 Complexity Growth")
    ns = [10, 100, 1000, 10000, 100000, 1000000]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=[str(n) for n in ns], y=[math.ceil(math.log2(n)) for n in ns],
                              name="Binary O(log n)", line=dict(color="#2980b9", width=3)))
    fig.add_trace(go.Scatter(x=[str(n) for n in ns], y=ns,
                              name="Linear O(n)", line=dict(color="#e74c3c", width=2, dash="dash")))
    fig.update_layout(title="Binary vs Linear — Steps Required", height=350,
                       xaxis_title="Dataset Size", yaxis_title="Steps", yaxis_type="log")
    st.plotly_chart(fig, use_container_width=True)


def _quick_sort():
    st.header("⚡ Quick Sort")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Time (Avg)", "O(n log n)")
    col2.metric("Time (Worst)", "O(n²)")
    col3.metric("Space", "O(log n)")
    col4.metric("In-Place", "Yes")

    st.subheader("🎯 Core Idea")
    st.markdown("""
Quick Sort uses **divide and conquer** with a **pivot element**:
1. **Choose a pivot** (typically last element)
2. **Partition**: move elements < pivot to left, elements > pivot to right
3. **Recursively sort** left and right partitions
4. Base case: partitions of size ≤ 1 are already sorted

**Key insight:** After partition, the pivot is in its **final sorted position** — forever.
""")

    st.code("""
def quick_sort(arr, low, high):
    \"\"\"Average: O(n log n) | Worst: O(n²) | Space: O(log n)\"\"\"
    if low < high:
        pivot_idx = partition(arr, low, high)
        quick_sort(arr, low, pivot_idx - 1)   # Sort left partition
        quick_sort(arr, pivot_idx + 1, high)  # Sort right partition

def partition(arr, low, high):
    pivot = arr[high]   # Choose last element as pivot
    i = low - 1         # Pointer for smaller elements

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]  # Swap

    arr[i+1], arr[high] = arr[high], arr[i+1]  # Place pivot
    return i + 1
""", language="python")

    st.subheader("🌍 Warehouse Use Case")
    st.success(
        "**Inventory Sorting:** Sort 50,000 products by value, weight, or demand level in milliseconds. "
        "Quick Sort is the standard library sort algorithm (Python's Timsort is a Quick/Merge hybrid)."
    )


def _merge_sort():
    st.header("🔀 Merge Sort")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Time (All cases)", "O(n log n)")
    col2.metric("Space", "O(n)")
    col3.metric("Stable", "Yes")
    col4.metric("In-Place", "No")

    st.subheader("🎯 Core Idea")
    st.markdown("""
Merge Sort **guarantees O(n log n)** in all cases:
1. **Divide:** Split array in half recursively until size = 1
2. **Conquer:** Arrays of size 1 are trivially sorted
3. **Merge:** Merge two sorted halves into one sorted array

**Key advantage over Quick Sort:** No worst-case O(n²) — always O(n log n).
""")

    st.code("""
def merge_sort(arr):
    \"\"\"Time: O(n log n) always | Space: O(n)\"\"\"
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left  = merge_sort(arr[:mid])   # Divide
    right = merge_sort(arr[mid:])   # Divide
    return merge(left, right)        # Conquer

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:     # Stable: equal goes to left
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]  # Append remainder
""", language="python")

    st.subheader("🌍 Warehouse Use Case")
    st.success(
        "**Guaranteed performance:** When sorting transaction logs or audit trails where "
        "worst-case matters, Merge Sort's O(n log n) guarantee is critical. Also required "
        "when stable sort is needed (preserve order of equal-valued items)."
    )


def _knapsack():
    st.header("🎒 0/1 Knapsack — Dynamic Programming")
    col1, col2, col3 = st.columns(3)
    col1.metric("Time", "O(n × W)")
    col2.metric("Space", "O(n × W)")
    col3.metric("Type", "Dynamic Programming")

    st.subheader("🎯 Core Idea")
    st.markdown("""
**Problem:** Given n items with weights and values, and a knapsack of capacity W,
select items to **maximize total value** without exceeding weight limit.

**DP Recurrence:**
```
dp[i][w] = max value using first i items with capacity w

dp[i][w] = dp[i-1][w]                         (don't take item i)
         = max(dp[i-1][w],
               dp[i-1][w - weight[i]] + value[i])  (take item i, if fits)
```

**Key:** Optimal substructure + overlapping subproblems → Dynamic Programming.
""")

    st.code("""
def knapsack_01(weights, values, W):
    \"\"\"Time: O(n*W) | Space: O(n*W)\"\"\"
    n = len(weights)
    dp = [[0] * (W+1) for _ in range(n+1)]

    for i in range(1, n+1):
        for w in range(W+1):
            dp[i][w] = dp[i-1][w]  # Don't take item i
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i][w],
                    dp[i-1][w - weights[i-1]] + values[i-1])

    # Backtrack to find which items were selected
    selected = []
    w = W
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected.append(i-1)
            w -= weights[i-1]

    return dp[n][W], selected
""", language="python")

    st.subheader("🌍 Warehouse Use Case")
    st.success(
        "**Truck/Container Loading:** Given a 50 kg truck, select which products maximize revenue. "
        "Used by Amazon Logistics, FedEx, and UPS for load planning. "
        "DP is essential because brute force (2ⁿ combinations) is infeasible for n > 30."
    )

    st.subheader("⚖️ DP vs Brute Force")
    data = [
        [10, "1,024", "O(2ⁿ)", "~0.001ms"],
        [20, "1,048,576", "O(2ⁿ)", "~1s"],
        [30, "1,073,741,824", "O(2ⁿ)", "~18 min"],
        [50, "1.1 × 10¹⁵", "O(2ⁿ)", "Years"],
        [50, "50 × 1000 = 50,000", "O(n×W)", "<1ms"],
    ]
    df = pd.DataFrame(data, columns=["n (items)", "Subproblems", "Complexity", "Est. Time"])
    st.dataframe(df, use_container_width=True, hide_index=True)


def _greedy():
    st.header("🏪 Greedy Algorithm — Storage Optimization")
    col1, col2, col3 = st.columns(3)
    col1.metric("Time", "O(n log n)")
    col2.metric("Space", "O(n)")
    col3.metric("Optimal", "Locally Optimal")

    st.subheader("🎯 Core Idea")
    st.markdown("""
A **Greedy Algorithm** makes the **locally optimal choice** at each step, hoping to find a global optimum.

**Greedy Storage Strategy:**
1. **Sort** all products by demand score (High=100, Medium=50, Low=10) → O(n log n)
2. **Assign greedily:** Always assign the current highest-demand product to the closest available zone
3. Result: High-demand products are physically nearest to the dispatch area

**Why it works here:** Demand scores are independent — assigning one product doesn't change another's score. This independence means greedy gives the globally optimal solution.
""")

    st.code("""
ZONE_DISTANCES = [5m, 15m, 30m, 50m, 70m]  # A→E
DEMAND_SCORE = {"High": 100, "Medium": 50, "Low": 10}

def greedy_storage(products, zone_capacities):
    \"\"\"Time: O(n log n) | Space: O(n)\"\"\"
    # Greedy choice: always process highest-demand first
    sorted_products = sorted(products,
        key=lambda p: DEMAND_SCORE[p.demand_level],
        reverse=True)  # O(n log n)

    zone_usage = [0] * len(zone_capacities)
    allocations = []

    for product in sorted_products:  # O(n)
        # Greedy: assign to closest zone with remaining capacity
        for zone_idx, cap in enumerate(zone_capacities):
            if zone_usage[zone_idx] < cap:
                zone_usage[zone_idx] += 1
                allocations.append((product, zone_idx))
                break  # Take closest available — greedy!

    return allocations
""", language="python")

    st.subheader("🌍 Real-World Impact")
    st.success(
        "**Amazon Fulfillment Centers:** High-velocity SKUs are placed in 'golden zones' — "
        "within 2m of the conveyor belt. This reduces average picker travel by 35-40%, "
        "enabling same-day delivery at scale. Greedy allocation runs in seconds for millions of SKUs."
    )

    st.subheader("⚡ Greedy vs Dynamic Programming")
    data = [
        ["Storage Allocation", "Greedy", "O(n log n)", "Yes (when independent)", "✅ Use Greedy"],
        ["Truck Loading (0/1)", "DP", "O(n × W)", "Yes (always)", "✅ Use DP"],
        ["Fractional Knapsack", "Greedy", "O(n log n)", "Yes", "✅ Use Greedy"],
        ["Shortest Path", "Greedy (Dijkstra)", "O(E log V)", "Yes (no neg edges)", "✅ Use Greedy"],
    ]
    df = pd.DataFrame(data, columns=["Problem", "Algorithm", "Complexity", "Optimal?", "Recommendation"])
    st.dataframe(df, use_container_width=True, hide_index=True)


def _heap():
    st.header("🏔️ Heap / Priority Queue")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Build Heap", "O(n)")
    col2.metric("Insert", "O(log n)")
    col3.metric("Extract Min/Max", "O(log n)")
    col4.metric("Peek", "O(1)")

    st.subheader("🎯 Core Idea")
    st.markdown("""
A **heap** is a complete binary tree satisfying the **heap property**:
- **Min-Heap:** Every parent ≤ its children (root = minimum)
- **Max-Heap:** Every parent ≥ its children (root = maximum)

**Used as a Priority Queue:** Always gives access to the highest-priority element in O(1).
""")

    st.code("""
import heapq  # Python's built-in min-heap

# MIN-HEAP — Low stock alerts (lowest qty = highest priority)
heap = []
for product in products:
    heapq.heappush(heap, (product.quantity, product))

# Always get the lowest-stock product first
qty, critical_product = heapq.heappop(heap)  # O(log n)

# MAX-HEAP — Dispatch priority (negate for max behavior)
dispatch_heap = []
for product in products:
    priority = demand_score * value / weight
    heapq.heappush(dispatch_heap, (-priority, product))

highest_priority = heapq.heappop(dispatch_heap)  # O(log n)
""", language="python")

    st.subheader("🌍 Warehouse Use Cases")
    st.success(
        "**1. Restock Alerts:** Min-heap keeps track of products needing restocking. "
        "The product with lowest stock always bubbles to the top for immediate action.\n\n"
        "**2. Dispatch Scheduling:** Max-heap prioritizes which orders to pack first "
        "based on customer SLA, order value, and demand — ensuring premium customers "
        "are served first without scanning the entire order queue."
    )


def _comparison():
    st.header("📊 Algorithm Complexity — Master Reference")

    st.subheader("⏱️ All Algorithms Used in This System")
    data = [
        ["Binary Search", "O(log n)", "O(1)", "O(1)", "O(log n)", "Searching sorted arrays"],
        ["Quick Sort", "O(n log n)", "O(n log n)", "O(n²)", "O(log n)", "General-purpose sorting"],
        ["Merge Sort", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", "Stable sorting, linked lists"],
        ["0/1 Knapsack DP", "O(n·W)", "O(n·W)", "O(n·W)", "O(n·W)", "Load optimization"],
        ["Greedy Storage", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", "Storage allocation"],
        ["Heap Build", "O(n)", "O(n)", "O(n)", "O(n)", "Priority queue creation"],
        ["Heap Insert/Extract", "O(log n)", "O(log n)", "O(log n)", "O(n)", "Priority queue ops"],
        ["Heap Sort", "O(n log n)", "O(n log n)", "O(n log n)", "O(1)", "In-place sort via heap"],
    ]
    df = pd.DataFrame(data, columns=[
        "Algorithm", "Avg Time", "Best Time", "Worst Time", "Space", "Best For"
    ])
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("📈 Complexity Classes — Visual Comparison")
    ns = list(range(1, 101))
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=ns, y=[1]*len(ns), name="O(1) — Constant", line=dict(color="#95a5a6", width=2)))
    fig.add_trace(go.Scatter(x=ns, y=[math.log2(n) for n in ns], name="O(log n) — Binary Search", line=dict(color="#2980b9", width=2)))
    fig.add_trace(go.Scatter(x=ns, y=ns, name="O(n) — Linear", line=dict(color="#27ae60", width=2)))
    fig.add_trace(go.Scatter(x=ns, y=[n * math.log2(n) for n in ns], name="O(n log n) — Merge/Quick Sort", line=dict(color="#f39c12", width=2)))
    fig.add_trace(go.Scatter(x=ns, y=[n ** 2 for n in ns], name="O(n²) — Bubble Sort", line=dict(color="#e74c3c", width=2, dash="dash")))
    fig.update_layout(
        title="Algorithm Complexity Growth",
        xaxis_title="Input Size (n)",
        yaxis_title="Operations",
        height=450,
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("💡 Which Algorithm When?")
    rules = [
        ["Need to find one item fast?", "Binary Search O(log n)", "Array must be sorted"],
        ["Sort large dataset, speed matters?", "Quick Sort O(n log n)", "Avoid nearly-sorted input"],
        ["Sort with guaranteed performance?", "Merge Sort O(n log n)", "Uses extra O(n) memory"],
        ["Maximize value within constraint?", "DP Knapsack O(n·W)", "W must be reasonably bounded"],
        ["Optimize greedily without constraints?", "Greedy O(n log n)", "Check independence assumption"],
        ["Always get min/max element fast?", "Heap O(log n)", "Best for streaming data"],
    ]
    rules_df = pd.DataFrame(rules, columns=["Scenario", "Use This Algorithm", "Caveat"])
    st.dataframe(rules_df, use_container_width=True, hide_index=True)

# 🏭 Smart Warehouse Inventory Optimization System

> A complete DAA (Design and Analysis of Algorithms) mini project demonstrating real-world algorithm applications in warehouse management, inspired by Amazon fulfillment centers.

---

## 📌 Project Overview

The Smart Warehouse Inventory Optimization System is a professional, interactive web application built with Python and Streamlit that simulates a real-world warehouse management system. Each feature demonstrates a core DAA algorithm with educational explanations, complexity analysis, and real-world business context.

---

## 🧠 Algorithms Demonstrated

| Algorithm | Complexity | Module | Use Case |
|-----------|-----------|--------|----------|
| **Binary Search** | O(log n) | Search Module | Fast product lookup by ID or name |
| **Quick Sort** | O(n log n) avg | Sorting Module | Sort inventory by value/weight/demand |
| **Merge Sort** | O(n log n) | Sorting Module | Stable sort with guaranteed performance |
| **0/1 Knapsack DP** | O(n × W) | Optimization | Truck loading to maximize revenue |
| **Greedy Algorithm** | O(n log n) | Optimization | Shelf zone allocation by demand |
| **Min-Heap / PQ** | O(log n) | Heap Module | Restock alerts and dispatch priority |
| **Max-Heap** | O(log n) | Heap Module | Highest-priority order dispatch |

---

## 🗂️ Folder Structure

```
warehouse_optimizer/
│
├── app.py                        # Main Streamlit entry point
├── README.md                     # This file
│
├── data/
│   └── products.csv              # 50 realistic warehouse products
│
├── algorithms/
│   ├── binary_search.py          # Binary search + linear comparison
│   ├── sorting.py                # Quick sort + merge sort
│   ├── knapsack.py               # 0/1 Knapsack dynamic programming
│   ├── greedy.py                 # Greedy shelf zone allocation
│   └── heap_priority.py          # Min/Max heap, priority queue
│
├── utils/
│   └── data_manager.py           # CRUD operations, CSV I/O
│
├── pages/
│   ├── dashboard.py              # KPIs, charts, alerts
│   ├── inventory.py              # Add/edit/delete/search products
│   ├── search.py                 # Binary search demo + comparison
│   ├── sorting_page.py           # Quick/Merge sort demo
│   ├── optimization.py           # Knapsack + Greedy optimization
│   ├── analytics.py              # Deep analytics, heatmaps
│   ├── heap_page.py              # Heap/PQ demo
│   └── algorithm_explanations.py # Educational DAA reference
│
└── .streamlit/
    └── config.toml               # Streamlit server configuration
```

---

## 🚀 Installation & Running

### Prerequisites
- Python 3.11+
- pip

### Install Dependencies
```bash
pip install streamlit pandas plotly matplotlib numpy fpdf2
```

### Run the Application
```bash
cd warehouse_optimizer
streamlit run app.py
```

The app will be available at `http://localhost:8501`

---

## 📱 Application Pages

### 1. 🏠 Dashboard
- Real-time KPI cards: total products, inventory value, high demand count, low stock alerts
- Category distribution bar chart
- Demand level pie chart
- Top 10 products by value
- Value vs Weight scatter analysis
- Low stock alert table

### 2. 📋 Inventory Management
- **View All** — filterable, searchable product table with color-coded demand
- **Add Product** — form with auto-generated product ID
- **Update Product** — dropdown selection + edit form
- **Delete Product** — confirmation before deletion

### 3. 🔍 Binary Search Module
- Search by Product ID or Product Name
- Step-by-step execution trace table
- Binary vs Linear comparison metrics (steps, time)
- Complexity growth chart (O(log n) vs O(n))
- Real-world impact explanation

### 4. ⚡ Sorting Module
- Choose: Quick Sort or Merge Sort
- Sort by: value, weight, quantity, demand level, or name
- Ascending or descending order
- Sort operations log
- Sorted results visualization
- Quick Sort vs Merge Sort comparison with pseudocode
- Complexity growth chart

### 5. 🚀 Optimization Module
**Knapsack — Truck Loading:**
- Adjustable truck weight capacity slider
- Dynamic programming table sample
- Selected vs rejected products visualization
- Capacity utilization progress bar

**Greedy — Storage Allocation:**
- Zone-based shelf assignment (Zone A to E)
- Zone utilization charts
- Distance to dispatch visualization
- Step-by-step greedy decision log

### 6. 📊 Analytics & Visualization
- Inventory value by category
- Quantity distribution pie chart
- Demand analytics stacked bar
- Value density chart (value per kg)
- Inventory heatmap (demand × category)
- Price range distribution
- Weight box plots by category
- Stock health analysis (Critical / Low / Healthy / Overstocked)

### 7. 🏔️ Heap & Priority Queue
- **Min-Heap:** Restock alerts sorted by urgency (lowest stock first)
- **Max-Heap:** Dispatch priority queue (highest score first)
- **Heap Sort:** Full demonstration with step log

### 8. 📚 Algorithm Explanations
- Deep-dive into each algorithm
- Pseudocode and Python implementation
- Complexity tables (Best / Average / Worst / Space)
- Real-world warehouse use cases
- Comparison charts and decision tables

---

## 📊 Sample Data

The system comes preloaded with 50 realistic warehouse products across 10 categories:

| Category | Products | Example |
|----------|----------|---------|
| Laptops | 5 | Apple MacBook Pro, Dell XPS, HP Pavilion |
| Mobile Phones | 5 | Samsung Galaxy S24, iPhone 15 Pro, Pixel 8 |
| Chargers | 5 | Apple 140W, Anker 100W GaN, Samsung 65W |
| Shoes | 5 | Nike Air Max, Adidas Ultraboost, Puma RS-X |
| Watches | 5 | Apple Watch S9, Galaxy Watch 6, Garmin Fenix |
| Headphones | 5 | Sony WH-1000XM5, AirPods Pro, Bose QC45 |
| Tablets | 5 | Samsung Tab S9, iPad Pro, Surface Pro 9 |
| Clothing | 5 | Nike Dri-FIT, North Face Puffer, Uniqlo Down |
| Grocery | 5 | Basmati Rice, Olive Oil, Whey Protein |
| Accessories | 5 | Anker PowerCore, Logitech MX Master, Samsung SSD |

---

## 🔮 Future Improvements

1. **Machine Learning Demand Forecasting** — predict future demand using LSTM/ARIMA
2. **Route Optimization (TSP)** — optimize picker routes using nearest neighbor heuristic
3. **Multi-warehouse Network** — graph algorithms for inter-warehouse transfers
4. **Real-time RFID Integration** — connect to IoT sensors for live stock updates
5. **Export to PDF** — generate full inventory and optimization reports
6. **A* Pathfinding** — optimize picker travel paths within the warehouse floor
7. **Authentication** — multi-user support with role-based access control

---

## 🎓 Educational Value

This project demonstrates:
- **Why algorithms matter:** Binary search does in 6 steps what linear takes 50 steps
- **Trade-offs:** Quick Sort vs Merge Sort (speed vs stability vs memory)
- **Problem classification:** When to use Greedy vs DP (independence assumption)
- **Data structures:** How heaps enable O(log n) priority access vs O(n) scanning
- **Real-world mapping:** Every algorithm tied to a real Amazon/logistics use case

---

*Built for DAA class presentation and faculty review.*

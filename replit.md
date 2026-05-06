# Smart Warehouse Inventory Optimization System

A DAA mini project demonstrating 6 real-world algorithms (Binary Search, Quick Sort, Merge Sort, 0/1 Knapsack DP, Greedy, Heap/PQ) through an interactive warehouse management system inspired by Amazon fulfillment centers.

## Run & Operate

- `cd warehouse_optimizer && streamlit run app.py` — run the Streamlit app (port 5000)
- Workflow: **Smart Warehouse App** — starts automatically
- Required env: none (CSV-backed, no database required)

## Stack

- Python 3.11, Streamlit, Pandas, Plotly, NumPy
- Data: CSV flat file (`warehouse_optimizer/data/products.csv`)
- No database, no external APIs

## Where things live

```
warehouse_optimizer/
├── app.py                     # Entry point + sidebar navigation
├── data/products.csv          # 50 preloaded warehouse products
├── algorithms/
│   ├── binary_search.py       # Binary search + linear comparison
│   ├── sorting.py             # Quick sort + merge sort
│   ├── knapsack.py            # 0/1 Knapsack DP
│   ├── greedy.py              # Greedy shelf zone allocation
│   └── heap_priority.py       # Min/Max heap, priority queue
├── utils/data_manager.py      # CRUD on CSV, statistics
├── pages/                     # One file per page/module
└── .streamlit/config.toml     # Port 5000, headless
```

## Architecture decisions

- CSV-backed storage for zero-dependency portability (no DB setup for demo)
- Each algorithm module is standalone and importable independently
- `applymap` → `map` on pandas Styler (breaking change in pandas 2.x)
- Streamlit page routing via sidebar `st.radio` + explicit imports per branch
- Weight scaled ×100 in Knapsack to handle float weights as integers in DP table

## Product

- **Dashboard:** KPI cards, demand distribution, low stock alerts, scatter plots
- **Inventory:** Full CRUD (add/edit/delete/filter) with color-coded demand levels
- **Binary Search:** Step-by-step trace, binary vs linear comparison chart
- **Sorting:** Quick Sort / Merge Sort with sort-op log and complexity charts
- **Optimization:** Knapsack truck loading (DP table) + Greedy shelf allocation
- **Analytics:** Heatmaps, price ranges, stock health, value density
- **Heap/PQ:** Min-heap restock alerts, Max-heap dispatch priority queue
- **Algorithm Explanations:** Educational reference for all 6 algorithms

## Gotchas

- Use `.map()` not `.applymap()` on pandas Styler objects (pandas ≥ 2.x)
- Streamlit app must be run from inside `warehouse_optimizer/` dir or the config.toml is not found
- Python path is set via `sys.path.insert(0, ...)` in app.py so page imports work

## Pointers

- `warehouse_optimizer/README.md` — full project documentation with installation steps

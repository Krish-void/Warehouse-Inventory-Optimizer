# 🏭 Smart Warehouse Inventory Optimization System

A professional-grade warehouse management simulation demonstrating the application of core **Design and Analysis of Algorithms (DAA)** in real-world logistics.

---

## 🚀 Overview
This application optimizes warehouse operations using various algorithms to manage inventory, sort products, optimize truck loading, and allocate storage zones efficiently.

## 🛠️ Tech Stack
- **Language:** Python 3.11+
- **Frontend Framework:** [Streamlit](https://streamlit.io/)
- **Data Processing:** Pandas, NumPy
- **Visualization:** Plotly, Matplotlib
- **Reporting:** fpdf2 (PDF Generation)

## 🧠 DAA Concepts Applied
1. **Divide & Conquer:** Binary Search, Quick Sort, Merge Sort
2. **Dynamic Programming:** 0/1 Knapsack for load optimization
3. **Greedy Strategy:** Zone-based storage allocation
4. **Data Structures:** Min/Max Heaps for Priority Queues

## 📂 Project Structure
- `warehouse_optimizer/`: Core application source code.
- `modules/`: Functional components (Dashboard, Inventory, etc.).
- `reference/`: Detailed DAA implementation and technical documentation.
- `env/`: Virtual environment for dependencies.

## 🏃 How to Run

1.  **Activate Environment**:
    ```bash
    source env/bin/activate
    ```
2.  **Install Requirements**:
    ```bash
    pip install -r warehouse_optimizer/requirements.txt
    ```
3.  **Run Application**:
    ```bash
    streamlit run warehouse_optimizer/app.py
    ```

---
*For detailed code explanations and algorithm complexities, refer to [reference/DAA_IMPLEMENTATION.md](reference/DAA_IMPLEMENTATION.md).*

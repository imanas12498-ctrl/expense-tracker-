# Expense Tracker (CSV/JSON)

| Field | Detail |
|---|---|
| **Intern ID** | CITS6880 |
| **Full Name** | Mohammad Anas Manuwar |
| **No. of Weeks** | 4 |
| **Project Name** | Expense Tracker (CSV/JSON) |
| **Project Scope** | A command-line personal finance tool that lets users add, view, update, delete, filter, and summarize expenses. Data is stored persistently in JSON and can be exported to CSV, demonstrating file handling, CRUD operations, and basic data analysis in Python. |

## 📌 Features
- Add new expenses with title, amount, category, and date
- View all expenses in a formatted table
- Update or delete any expense by ID
- Filter expenses by category
- Category-wise spending summary with totals
- Export all data to a CSV file
- Data persisted automatically in `expenses.json`

## 🛠️ Tech Stack
- Python 3 (standard library only: `json`, `csv`, `os`, `datetime`)
- No external dependencies required

## 📂 Project Structure
```
01-expense-tracker/
├── expense_tracker.py     # Main application (ExpenseTracker class + CLI menu)
├── demo.py                # Auto-populates sample data & prints a demo run
├── sample_output.txt      # Captured output of demo.py (for documentation)
├── demo_expenses.json     # Sample generated data file
├── demo_export.csv        # Sample CSV export
├── requirements.txt
└── README.md
```

## ▶️ How to Run

Interactive mode:
```bash
python3 expense_tracker.py
```

Demo mode (no manual input, generates sample data + summary):
```bash
python3 demo.py
```

## 🧪 Sample Output
See `sample_output.txt` for a full captured run, including a category-wise summary:
```
📊 Spending Summary by Category
-----------------------------------
Food                ₹2050.00
Transport           ₹350.00
Entertainment       ₹1149.00
Utilities           ₹2200.00
-----------------------------------
Total               ₹5749.00
```

## 🚀 Possible Extensions
- Add a GUI using Tkinter or a web UI using Streamlit
- Add monthly/weekly budget limits with alerts
- Add charts (matplotlib) for visual spending trends

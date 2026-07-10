"""
Demo script - populates sample expenses and prints a summary.
Run this to see the tracker in action without manual input.
"""

from expense_tracker import ExpenseTracker

tracker = ExpenseTracker(data_file="demo_expenses.json")

sample_data = [
    ("Grocery Shopping", 1200, "Food", "2025-07-01"),
    ("Uber Ride", 350, "Transport", "2025-07-02"),
    ("Netflix Subscription", 649, "Entertainment", "2025-07-03"),
    ("Electricity Bill", 2200, "Utilities", "2025-07-04"),
    ("Restaurant Dinner", 850, "Food", "2025-07-05"),
    ("Movie Tickets", 500, "Entertainment", "2025-07-06"),
]

print("Adding sample expenses...\n")
for title, amount, category, date in sample_data:
    tracker.add_expense(title, amount, category, date)

print("\n--- All Expenses ---")
tracker.view_expenses()

tracker.summary_by_category()

tracker.export_to_csv("demo_export.csv")

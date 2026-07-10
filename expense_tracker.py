"""
Expense Tracker (CSV/JSON based)
----------------------------------
A command-line application to track personal expenses.
Supports adding, viewing, filtering, updating, deleting,
and summarizing expenses. Data is persisted in a JSON file
and can be exported to CSV.

Author  : Mohammad Anas Manuwar
Intern ID: CITS6880
"""

import json
import csv
import os
from datetime import datetime

DATA_FILE = "expenses.json"


class ExpenseTracker:
    """Handles all core logic for storing and manipulating expenses."""

    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file
        self.expenses = self._load_data()

    # ---------- Persistence ----------
    def _load_data(self):
        """Load expenses from the JSON file, or start fresh if none exists."""
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    return []
        return []

    def _save_data(self):
        """Persist the current expense list back to the JSON file."""
        with open(self.data_file, "w") as f:
            json.dump(self.expenses, f, indent=4)

    # ---------- CRUD Operations ----------
    def add_expense(self, title, amount, category, date=None):
        """Add a new expense entry."""
        expense = {
            "id": len(self.expenses) + 1,
            "title": title,
            "amount": float(amount),
            "category": category,
            "date": date or datetime.now().strftime("%Y-%m-%d"),
        }
        self.expenses.append(expense)
        self._save_data()
        print(f"✅ Expense added: {title} - ₹{amount} ({category})")

    def view_expenses(self):
        """Print all expenses in a readable table format."""
        if not self.expenses:
            print("No expenses recorded yet.")
            return
        print(f"{'ID':<4}{'Title':<20}{'Amount':<10}{'Category':<15}{'Date':<12}")
        print("-" * 61)
        for e in self.expenses:
            print(f"{e['id']:<4}{e['title']:<20}{e['amount']:<10}{e['category']:<15}{e['date']:<12}")

    def update_expense(self, expense_id, **kwargs):
        """Update fields of an existing expense by ID."""
        for e in self.expenses:
            if e["id"] == expense_id:
                e.update({k: v for k, v in kwargs.items() if v is not None})
                self._save_data()
                print(f"✅ Expense {expense_id} updated.")
                return
        print(f"❌ Expense with ID {expense_id} not found.")

    def delete_expense(self, expense_id):
        """Delete an expense by ID."""
        before = len(self.expenses)
        self.expenses = [e for e in self.expenses if e["id"] != expense_id]
        if len(self.expenses) < before:
            self._save_data()
            print(f"🗑️  Expense {expense_id} deleted.")
        else:
            print(f"❌ Expense with ID {expense_id} not found.")

    # ---------- Analysis ----------
    def filter_by_category(self, category):
        """Return all expenses matching a given category."""
        return [e for e in self.expenses if e["category"].lower() == category.lower()]

    def total_spent(self):
        """Return the total amount spent across all expenses."""
        return sum(e["amount"] for e in self.expenses)

    def summary_by_category(self):
        """Print a category-wise spending summary."""
        summary = {}
        for e in self.expenses:
            summary[e["category"]] = summary.get(e["category"], 0) + e["amount"]
        print("\n📊 Spending Summary by Category")
        print("-" * 35)
        for cat, amt in summary.items():
            print(f"{cat:<20}₹{amt:.2f}")
        print("-" * 35)
        print(f"{'Total':<20}₹{self.total_spent():.2f}")

    # ---------- Export ----------
    def export_to_csv(self, filename="expenses_export.csv"):
        """Export all expenses to a CSV file."""
        if not self.expenses:
            print("No data to export.")
            return
        with open(filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "title", "amount", "category", "date"])
            writer.writeheader()
            writer.writerows(self.expenses)
        print(f"📁 Exported to {filename}")


def main_menu():
    """Interactive command-line menu for the expense tracker."""
    tracker = ExpenseTracker()

    menu = """
========== EXPENSE TRACKER ==========
1. Add Expense
2. View All Expenses
3. Update Expense
4. Delete Expense
5. Filter by Category
6. Summary by Category
7. Export to CSV
8. Exit
======================================
"""
    while True:
        print(menu)
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            title = input("Title: ")
            amount = input("Amount: ")
            category = input("Category: ")
            date = input("Date (YYYY-MM-DD) [Enter for today]: ") or None
            try:
                tracker.add_expense(title, amount, category, date)
            except ValueError:
                print("❌ Invalid amount entered.")

        elif choice == "2":
            tracker.view_expenses()

        elif choice == "3":
            try:
                eid = int(input("Enter Expense ID to update: "))
                title = input("New Title (Enter to skip): ") or None
                amount = input("New Amount (Enter to skip): ")
                amount = float(amount) if amount else None
                category = input("New Category (Enter to skip): ") or None
                tracker.update_expense(eid, title=title, amount=amount, category=category)
            except ValueError:
                print("❌ Invalid input.")

        elif choice == "4":
            try:
                eid = int(input("Enter Expense ID to delete: "))
                tracker.delete_expense(eid)
            except ValueError:
                print("❌ Invalid ID.")

        elif choice == "5":
            category = input("Enter category to filter: ")
            results = tracker.filter_by_category(category)
            if results:
                for e in results:
                    print(e)
            else:
                print("No expenses found in this category.")

        elif choice == "6":
            tracker.summary_by_category()

        elif choice == "7":
            tracker.export_to_csv()

        elif choice == "8":
            print("Goodbye! 👋")
            break

        else:
            print("❌ Invalid choice, please try again.")


if __name__ == "__main__":
    main_menu()

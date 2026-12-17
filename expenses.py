"""Command line expense tracker (data stored in a CSV file).

The file emma_expenses.csv shipped with the project already contains a full
year of expenses, so the statistics are meaningful from the first run.
"""
import math
import csv
import os
from datetime import datetime

FILENAME = "emma_expenses.csv"  # or "personnal_expenses.csv"
COLUMNS = ["date", "category", "description", "amount"]


class Expense:
    """One expense, with its values already converted to the right type.

    A CSV file only stores text, so the amount arrives as "68.72" and not as a
    number: the conversion is done once, here.
    """

    def __init__(self, date, category, description, amount):
        self.date = date  # kept as text, e.g. "05/03/2025"
        self.category = category
        self.description = description
        self.amount = float(amount)

    def to_row(self):
        """Return the expense as a list of texts, ready to be written in the CSV."""
        return [self.date, self.category, self.description, f"{self.amount:.2f}"]


def read_expenses():
    """Return the list of expenses saved in the CSV file."""
    if not os.path.exists(FILENAME):
        return []

    expenses = []

    with open(FILENAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        # Each row is a dictionary of texts: we turn it into an Expense.
        for row in reader:
            expense = Expense(
                row["date"], row["category"], row["description"], row["amount"]
            )
            expenses.append(expense)

    return expenses


def save_expense(expense):
    """Append one expense at the end of the CSV file."""
    file_exists = os.path.exists(FILENAME)

    with open(FILENAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # A brand new file needs its header line first.
        if not file_exists:
            writer.writerow(COLUMNS)

        writer.writerow(expense.to_row())


def show_history():
    """Display every saved expense along with the total."""
    expenses = read_expenses()

    if not expenses:
        print("No expense saved yet, add one first.\n")
        return

    print("\n--- Expense history ---")
    header = f"{'Date':<12}{'Category':<20}{'Description':<30}{'Amount':>10}"
    print(header)

    total = 0
    for expense in expenses:
        line = (
            f"{expense.date:<12}{expense.category:<20}"
            f"{expense.description:<30}{expense.amount:>10.2f}"
        )
        print(line)
        total += expense.amount

    print(f"\nTotal: {total:.2f} EUR over {len(expenses)} expense(s).\n")


def add_expense():
    """Ask for the details of an expense and append it to the CSV file."""
    category = input("Category (e.g. groceries, transport): ").strip()
    description = input("Description: ").strip()

    # In French a comma is used for decimals, but Python needs a dot.
    answer = input("Amount in euros: ").strip().replace(",", ".")

    try:
        amount = float(answer)
    except ValueError:
        print("Invalid amount, the expense was not saved.\n")
        return

    today = datetime.now().strftime("%d/%m/%Y")
    expense = Expense(today, category, description, amount)
    save_expense(expense)

    print(f"Expense of {expense.amount:.2f} EUR saved.\n")

def simulate_mortgage():

    """ Simulation de prêt immobiler """
    expenses = read_expenses()

    print("=== Mortgage simulation ===")

    """ les entrées utilisateur pour le revenu mensuel et le pret immobilier cible """
    while True:
        try:
            monthly_income = float(
                input("Enter your monthly income in euros: ").strip().replace(",", ".")
            )
            mortgage_price = float(
                input("Enter the target mortgage price in euros: ").strip().replace(",", ".")
            )
            
        except ValueError:
            print("Invalid input. Please enter numeric values for income and mortgage price.")
            continue
        if monthly_income <= 0 or mortgage_price <= 0:
            print("Income and mortgage price must be positive numbers.")
            continue
        break

    """Calcule de la moyenne de logement"""


    list_categories = []
    for expense in expenses:
        if expense.category == "housing":
            list_categories.append(expense.amount)
   
    average_houssing_expense = sum(list_categories) / len(list_categories) if list_categories else 0
    print(f"Average monthly housing expense: {average_houssing_expense:.2f} EUR")


    """Convertir les dates des dépenses."""
    dated_expenses = []
    for expense in expenses:
        expense_date_text = expense.date
        expense_datetime = datetime.strptime(expense_date_text, "%d/%m/%Y")
        expense_date = expense_datetime.date()
        dated_expense = (expense_date, expense)
        dated_expenses.append(dated_expense)

    """transformer les dates limites en index."""
    most_recent_expense_date = max(
        date_from_pair for date_from_pair, _ in dated_expenses
    )
    oldest_expense_date = min(
        date_from_pair for date_from_pair, _ in dated_expenses
    )
    
    latest_month_index = (
        most_recent_expense_date.year * 12 + most_recent_expense_date.month - 1
    )
    oldest_month_index = (
        oldest_expense_date.year * 12 + oldest_expense_date.month - 1
    )

    """la moyenne des économies mensuelles"""
    savings=[]

    for month_index in range(oldest_month_index, latest_month_index + 1):
        year, month_offset = divmod(month_index, 12)
        month_number = month_offset + 1


        amount_expense = 0
        

        for expense_date, expense in dated_expenses:
            if (
                expense_date.year == year
                and expense_date.month == month_number
                ):
                amount_expense = amount_expense + expense.amount
        saving= monthly_income - amount_expense
        savings.append(saving)

    average_savings = sum(savings) / len(savings)

    print(f"Average monthly savings: {average_savings:.2f} EUR")

    monthly_available_funds = average_savings + average_houssing_expense

    print(f"Monthly available funds for mortgage: {monthly_available_funds:.2f} EUR")

    maximum_debt = monthly_available_funds * 0.35

    print(f"Maximum debt for mortgage: {maximum_debt:.2f} EUR")

    number_of_repayment_months = math.ceil(mortgage_price / maximum_debt)

    number_of_repayment_years , remaining_months = divmod(number_of_repayment_months, 12)
    

    print(f"Number of years to repay the mortgage: {number_of_repayment_years} years and {remaining_months} months")

    if number_of_repayment_months > 25 * 12:
        print("Warning: The mortgage cannot be repaid within the specified years.")


def show_menu():
    """Display the available choices."""
    print("=== Expense tracker ===")
    print("1. Show history")
    print("2. Add an expense")
    print("5. Mortgage simulation")
    print("6. Quit")


def main():
    while True:
        show_menu()
        choice = input("Your choice: ").strip()

        if choice == "1":
            show_history()
        elif choice == "2":
            add_expense()
        elif choice == "5":
            simulate_mortgage()
        elif choice == "6":
            print("See you soon!")
            break
        else:
            print("Invalid choice, please enter a number between 1 and 6.\n")


if __name__ == "__main__":
    main()
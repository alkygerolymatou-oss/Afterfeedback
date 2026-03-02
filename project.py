import matplotlib.pyplot as plt


def add_income():
    """
    Ask user for monthly income (can only be set once).
    Returns:
        float: income amount
    """
    while True:
        try:
            income = float(input("Enter your monthly income: "))
            if income <= 0:
                print("Income must be greater than 0.")
            else:
                print("Income recorded successfully.")
                return income
        except ValueError:
            print("Please enter a valid number.")


def add_expense(expenses, limits):
    """
    Adds expense to selected category and checks spending limit.
    """
    print("\nAvailable categories:")
    for category in expenses:
        print("-", category)

    category = input("Enter expense category: ").lower()

    if category not in expenses:
        print("Category does not exist.")
        return

    try:
        amount = float(input("Enter expense amount: "))
        if amount < 0:
            print("Expense cannot be negative.")
            return

        expenses[category] += amount

        # Limit check
        if expenses[category] > limits[category]:
            print(f"Warning: You exceeded the limit for {category}!")

        print("Expense added successfully.")

    except ValueError:
        print("Invalid amount entered.")


def calculate_total_expenses(expenses):
    return sum(expenses.values())


def calculate_savings(income, total_expenses):
    return income - total_expenses


def show_summary(income, expenses):
    print("\n----- Budget Summary -----")
    print(f"Income: {income:.2f}")

    print("\nExpenses:")
    for category, amount in expenses.items():
        print(f"{category}: {amount:.2f}")

    total = calculate_total_expenses(expenses)
    savings = calculate_savings(income, total)

    print(f"\nTotal Expenses: {total:.2f}")
    print(f"Savings: {savings:.2f}")

    if income > 0:
        percentage_saved = (savings / income) * 100
        print(f"Savings Percentage: {percentage_saved:.1f}%")

    if savings < 0:
        print("Warning: You are overspending!")


def show_chart(expenses):
    """
    Displays improved pie chart.
    """
    categories = []
    amounts = []

    for category, amount in expenses.items():
        if amount > 0:
            categories.append(category)
            amounts.append(amount)

    if not amounts:
        print("No expenses to display.")
        return

    plt.figure(figsize=(7, 7))
    plt.pie(amounts, labels=categories, autopct="%1.1f%%", startangle=90)
    plt.title("Expense Distribution")
    plt.tight_layout()
    plt.show(block=True)


def save_to_file(income, expenses):
    """
    Saves summary to a text file.
    """
    with open("budget_summary.txt", "w") as file:
        file.write("----- Budget Summary -----\n")
        file.write(f"Income: {income:.2f}\n\n")
        file.write("Expenses:\n")

        for category, amount in expenses.items():
            file.write(f"{category}: {amount:.2f}\n")

        total = calculate_total_expenses(expenses)
        savings = calculate_savings(income, total)

        file.write(f"\nTotal Expenses: {total:.2f}\n")
        file.write(f"Savings: {savings:.2f}\n")

    print("Summary saved to budget_summary.txt")


def main():

    expenses = {
        "rent": 0,
        "food": 0,
        "transport": 0,
        "entertainment": 0,
        "utilities": 0,
        "subscriptions": 0,
        "shopping": 0,
        "health": 0,
        "education": 0,
        "other": 0
    }

    # Spending limits per category
    limits = {
        "rent": 800,
        "food": 400,
        "transport": 150,
        "entertainment": 200,
        "utilities": 250,
        "subscriptions": 100,
        "shopping": 300,
        "health": 200,
        "education": 500,
        "other": 150
    }

    income = None

    while True:
        print("\n--- Student Budget Tracker ---")
        print("1. Add monthly income")
        print("2. Add expense")
        print("3. Show summary")
        print("4. Show expense chart")
        print("5. Save summary to file")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            if income is None:
                income = add_income()
            else:
                print("Income has already been set.")

        elif choice == "2":
            if income is None:
                print("Please enter income first.")
            else:
                add_expense(expenses, limits)

        elif choice == "3":
            if income is None:
                print("Please enter income first.")
            else:
                show_summary(income, expenses)

        elif choice == "4":
            show_chart(expenses)

        elif choice == "5":
            if income is None:
                print("Please enter income first.")
            else:
                save_to_file(income, expenses)

        elif choice == "6":
            print("Exiting program.")
            break

        else:
            print("Invalid option. Choose 1-6.")


main()
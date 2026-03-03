import matplotlib.pyplot as plt


# =====================================================
# INCOME
# =====================================================

def add_income():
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


# =====================================================
# EXPENSE MANAGEMENT
# =====================================================

def add_expense(expenses, limits):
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

        if expenses[category] > limits[category]:
            print(f"Warning: You exceeded the limit for {category}!")

        print("Expense added successfully.")

    except ValueError:
        print("Invalid amount entered.")


def modify_expense(expenses):
    print("\nCategories:")
    for category in expenses:
        print("-", category)

    category = input("Choose category to modify: ").lower()

    if category not in expenses:
        print("Invalid category.")
        return

    print("1. Reduce amount")
    print("2. Reset to zero")

    choice = input("Choose option: ")

    if choice == "1":
        try:
            amount = float(input("Enter amount to subtract: "))
            if amount < 0:
                print("Invalid amount.")
                return
            expenses[category] = max(0, expenses[category] - amount)
            print("Expense updated.")
        except ValueError:
            print("Invalid input.")
    elif choice == "2":
        expenses[category] = 0
        print("Category reset.")
    else:
        print("Invalid option.")


# =====================================================
# CALCULATIONS
# =====================================================

def calculate_total_expenses(expenses):
    return sum(expenses.values())


def calculate_savings(income, total):
    return income - total


# =====================================================
# SUMMARY
# =====================================================

def show_summary(income, expenses):
    print("\n===== Budget Summary =====")
    print(f"Income: {income:.2f}")

    print("\nExpenses:")
    for category, amount in expenses.items():
        print(f"{category}: {amount:.2f}")

    total = calculate_total_expenses(expenses)
    savings = calculate_savings(income, total)

    print(f"\nTotal Expenses: {total:.2f}")
    print(f"Savings: {savings:.2f}")

    if income > 0:
        print(f"Savings Rate: {(savings/income)*100:.1f}%")

    if total > 0:
        biggest = max(expenses, key=expenses.get)
        print(f"Biggest Spending Category: {biggest} ({expenses[biggest]:.2f})")

    if savings < 0:
        print("Warning: You are overspending!")


# =====================================================
# VISUALIZATION
# =====================================================

def show_chart(expenses):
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
    plt.show()


# =====================================================
# FILE HANDLING
# =====================================================

def save_to_file(income, expenses):
    with open("budget_data.txt", "w") as file:
        file.write(f"{income}\n")
        for category, amount in expenses.items():
            file.write(f"{category},{amount}\n")
    print("Data saved successfully.")


def load_from_file(expenses):
    try:
        with open("budget_data.txt", "r") as file:
            lines = file.readlines()

            income = float(lines[0].strip())

            for line in lines[1:]:
                category, amount = line.strip().split(",")
                expenses[category] = float(amount)

        print("Data loaded successfully.")
        return income

    except FileNotFoundError:
        print("No saved data found.")
        return None


# =====================================================
# ADVANCED FINANCIAL ANALYSIS ENGINE
# =====================================================

def give_advice(income, expenses, limits):

    print("\n========== Financial Analysis Report ==========")

    total = calculate_total_expenses(expenses)
    savings = calculate_savings(income, total)

    if income == 0:
        print("Income not set.")
        return

    savings_rate = savings / income
    print(f"Savings Rate: {savings_rate * 100:.1f}%")

    # ----- Financial Score -----
    score = 5

    if savings_rate >= 0.3:
        score += 3
    elif savings_rate >= 0.2:
        score += 2
    elif savings_rate >= 0.1:
        score += 1
    else:
        score -= 2

    if savings < 0:
        score -= 3

    for category in expenses:
        if expenses[category] > limits[category]:
            score -= 1

    score = max(1, min(10, score))
    print(f"Financial Health Score: {score}/10")

    # ----- Risk Classification -----
    if savings < 0:
        risk = "CRITICAL"
    elif savings_rate < 0.1:
        risk = "HIGH"
    elif savings_rate < 0.2:
        risk = "MODERATE"
    elif savings_rate < 0.3:
        risk = "STABLE"
    else:
        risk = "STRONG"

    print(f"Financial Risk Level: {risk}")

    # ----- 12 Month Projection -----
    yearly_savings = savings * 12
    yearly_expenses = total * 12

    print("\n--- 12-Month Projection ---")
    print(f"Projected Annual Expenses: {yearly_expenses:.2f}")
    print(f"Projected Annual Savings: {yearly_savings:.2f}")

    # ----- Optimization Engine -----
    print("\n--- Budget Optimization ---")
    target_savings = income * 0.2
    required_cut = target_savings - savings

    if required_cut > 0:
        print(f"To reach 20% savings, reduce spending by: {required_cut:.2f}")
        sorted_expenses = sorted(expenses.items(), key=lambda x: x[1], reverse=True)
        for category, amount in sorted_expenses:
            if amount > 0:
                suggestion = min(amount * 0.2, required_cut)
                print(f"→ Reduce {category} by {suggestion:.2f}")
                required_cut -= suggestion
                if required_cut <= 0:
                    break
    else:
        print("You already meet or exceed the 20% savings rule.")

    print("===============================================")


# =====================================================
# MAIN PROGRAM
# =====================================================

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
        print("\n===== Student Budget Tracker Analytics Pro =====")
        print("1. Add income")
        print("2. Add expense")
        print("3. Modify expense")
        print("4. Show summary")
        print("5. Show chart")
        print("6. Save data")
        print("7. Load data")
        print("8. Financial analysis")
        print("9. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            if income is None:
                income = add_income()
            else:
                print("Income already set.")

        elif choice == "2":
            if income is None:
                print("Enter income first.")
            else:
                add_expense(expenses, limits)

        elif choice == "3":
            modify_expense(expenses)

        elif choice == "4":
            if income is None:
                print("Enter income first.")
            else:
                show_summary(income, expenses)

        elif choice == "5":
            show_chart(expenses)

        elif choice == "6":
            if income is None:
                print("Enter income first.")
            else:
                save_to_file(income, expenses)

        elif choice == "7":
            loaded_income = load_from_file(expenses)
            if loaded_income is not None:
                income = loaded_income

        elif choice == "8":
            if income is None:
                print("Enter income first.")
            else:
                give_advice(income, expenses, limits)

        elif choice == "9":
            print("Exiting program.")
            break

        else:
            print("Invalid option.")


main()
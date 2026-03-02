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
    Displays expense distribution pie chart.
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
    Saves summary to text file.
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


def give_advice(income, expenses, limits):
    """
    Advanced financial analysis including:
    - Financial health score
    - Risk classification
    - Financial personality type
    - Budget optimization engine
    - 12-month projection
    - Emergency fund estimation
    """

    print("\n===== Financial Analysis Report =====")

    total = calculate_total_expenses(expenses)
    savings = calculate_savings(income, total)

    if income == 0:
        print("Income not set.")
        return

    savings_rate = savings / income
    print(f"Savings Rate: {savings_rate * 100:.1f}%")

    # ----- Financial Health Score -----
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

    limit_violations = 0
    for category in expenses:
        if expenses[category] > limits[category]:
            score -= 1
            limit_violations += 1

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

    # ----- Financial Personality Type -----
    if savings < 0:
        personality = "RISKY SPENDER"
    elif savings_rate < 0.15:
        personality = "CAREFREE SPENDER"
    elif savings_rate < 0.3:
        personality = "BALANCED PLANNER"
    else:
        personality = "STRATEGIC SAVER"

    print(f"Financial Personality Type: {personality}")

    if limit_violations > 0:
        print(f"Budget Limit Breaches: {limit_violations} categories exceeded.")

    # ----- Category Analysis -----
    print("\n--- Category Analysis ---")
    for category, amount in expenses.items():
        if income > 0 and amount > 0:
            percentage = amount / income
            if percentage > 0.35:
                print(f"{category.capitalize()} is very high ({percentage*100:.1f}% of income).")
            elif percentage > 0.25:
                print(f"{category.capitalize()} is moderately high ({percentage*100:.1f}%).")

    # ======================================================
    # BUDGET OPTIMIZATION ENGINE
    # ======================================================

    print("\n--- Budget Optimization Engine ---")

    target_savings = income * 0.20  # 20% savings rule
    required_cut = target_savings - savings

    if required_cut > 0:
        print(f"To reach 20% savings, reduce spending by: {required_cut:.2f}")

        # Sort categories by highest spending first
        sorted_expenses = sorted(expenses.items(), key=lambda x: x[1], reverse=True)

        for category, amount in sorted_expenses:
            if amount > 0:
                suggested_reduction = min(amount * 0.20, required_cut)
                print(f"→ Reduce {category} by approximately {suggested_reduction:.2f}")
                required_cut -= suggested_reduction
                if required_cut <= 0:
                    break
    else:
        print("You already meet or exceed the 20% savings rule.")

    # ----- 12-Month Projection -----
    print("\n--- 12-Month Financial Projection ---")

    yearly_savings = savings * 12
    yearly_expenses = total * 12

    print(f"Projected Annual Expenses: {yearly_expenses:.2f}")
    print(f"Projected Annual Savings: {yearly_savings:.2f}")

    if yearly_savings > 0:
        print("At your current rate, you are building wealth annually.")
    else:
        print("At your current rate, you will accumulate annual debt.")

    # ----- Emergency Fund Estimation -----
    print("\n--- Emergency Fund Analysis ---")

    if total > 0 and savings > 0:
        months_needed = (total * 6) / savings
        print("Target: 6 months of expenses as emergency fund.")
        print(f"Estimated time to reach that goal: {months_needed:.1f} months.")
    else:
        print("Emergency fund growth not possible at current savings rate.")

    # ----- Strategic Guidance -----
    print("\n--- Strategic Recommendation ---")

    if risk == "CRITICAL":
        print("Immediate spending reduction required.")
        print("Focus on eliminating discretionary expenses first.")
    elif risk == "HIGH":
        print("Reduce variable expenses and increase savings discipline.")
    elif risk == "MODERATE":
        print("Monitor spending carefully and aim for 20% savings rate.")
    elif risk == "STABLE":
        print("Good financial balance. Consider optimizing investments.")
    else:
        print("Excellent financial stability. Explore long-term investments.")

    print("\n===== End of Report =====")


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
        print("\n--- Student Budget Tracker Analytics Edition ---")
        print("1. Add monthly income")
        print("2. Add expense")
        print("3. Show summary")
        print("4. Show expense chart")
        print("5. Save summary to file")
        print("6. Get financial analysis")
        print("7. Exit")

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
            if income is None:
                print("Please enter income first.")
            else:
                give_advice(income, expenses, limits)

        elif choice == "7":
            print("Exiting program.")
            break

        else:
            print("Invalid option. Choose 1-7.")


main()
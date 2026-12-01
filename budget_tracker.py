def is_valid_number(text):
    clean_text = text.strip()
    if clean_text.count(".") <= 1 and clean_text.replace(".", "", 1).isdigit():
        return True
    else:
        return False


def load_expenses(filename):
    expenses_list = []
    with open(filename, "r") as file:
        for line in file:
            clean_line = line.strip()
            if clean_line != "":
                parts = clean_line.split(",")
                record = [parts[0], parts[1], parts[2], float(parts[3])]
                expenses_list.append(record)
    return expenses_list


def get_budget():
    budget_input = input("Enter your monthly budget limit: ")
    while not is_valid_number(budget_input):
        print("Invalid input! Please enter a positive number.")
        budget_input = input("Enter your monthly budget limit: ")
    return float(budget_input)


def add_expense(expenses_list):
    new_expenses = []
    choice = "yes"

    while choice.lower() == "yes":
        expense_date = input("Enter date (YYYY-MM-DD): ")
        category = input("Enter category (Housing/Food/Transport/Bills): ")
        item_name = input("Enter item name: ")
        amount_input = input("Enter amount: ")

        if is_valid_number(amount_input):
            amount = float(amount_input)
            record = [expense_date, category, item_name, amount]
            expenses_list.append(record)
            new_expenses.append(record)
            print(f"Added: {item_name} ({amount:.2f})")
        else:
            print("Invalid amount! Entry skipped.")

        choice = input("Do you want to add another expense? (yes/no): ")

    return new_expenses


def calculate_total(expenses_list):
    total = 0.0
    for item in expenses_list:
        total = total + item[3]
    return total


def calculate_category_total(expenses_list, target_category):
    cat_total = 0.0
    for item in expenses_list:
        if item[1].lower() == target_category.lower():
            cat_total = cat_total + item[3]
    return cat_total


def check_budget(total_spent, monthly_budget):
    print(f"\nTotal Spending: {total_spent:.2f}")
    print(f"Monthly Budget: {monthly_budget:.2f}")
    if total_spent > monthly_budget:
        over = total_spent - monthly_budget
        print(f"WARNING: You exceeded your budget by {over:.2f}!")
    else:
        remaining = monthly_budget - total_spent
        print(f"Remaining savings: {remaining:.2f}")


def save_expenses(filename, new_expenses):
    with open(filename, "a") as file:
        for item in new_expenses:
            file.write(f"{item[0]},{item[1]},{item[2]},{item[3]:.2f}\n")


# Main program
filename = "expenses.csv"

file_init = open(filename, "a")
file_init.close()

expenses_list = load_expenses(filename)
monthly_budget = get_budget()
new_expenses = add_expense(expenses_list)

print("\n--- Category Summary ---")
for cat in ["Housing", "Food", "Transport", "Bills"]:
    cat_sum = calculate_category_total(expenses_list, cat)
    print(f"{cat}: {cat_sum:.2f}")

total_spent = calculate_total(expenses_list)
check_budget(total_spent, monthly_budget)
save_expenses(filename, new_expenses)
print(f"Saved {len(new_expenses)} new item(s) to {filename}.")

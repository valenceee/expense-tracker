# Project Installment 7: remembers and never crashes | Author: Carmen Rianna C. Rebamba

divider = ("=" * 40)
divider2 = ("-" * 40)

def print_banner():
    """ Prints the banner and uses the divider """
    print(f"{divider}\n\tEXPENSE TRACKER\n\t\"Ang mahal\" to \"May Gcash?\"\n{divider}")
    
def print_menu():
    """ Prints the MENU """
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit\n")

def print_footer(name):
    """ Prints the goodbye message and Installment 7 footer """
    print(f"Goodbye, {name}!")
    print(f"{divider2}\nMade by: Carmen Rianna C. Rebamba | Installment 7\n{divider}")

def calculate_tax(subtotal, tax_percent):
    """ Calculates the tax and returning it """
    return subtotal * (tax_percent * 0.01)

def size_message(amount):
    """ Returning the size message based on the if-else condition """
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."

def ask_number(prompt):
    """ Ask until the user types a number. Return it as a float. """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")

def load_expenses():
    """ Load saved expenses from expenses.csv and will return them as a list """
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                record = {
                    "item": parts[0],
                    "amount": float(parts[1]),
                    "category": parts[2]
                }
                expenses.append(record)
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses

def save_expenses(expenses):
    """ Saves the expenses.csv with what the current expenses is """
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")

def add_expense(expenses):
    """ Still keeps it in record but it will first strip it before saving, then print the size message """
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    record = {
        "item": item,
        "amount": amount,
        "category": category
    }
    expenses.append(record)
    save_expenses(expenses)
    print(size_message(amount))

def show_expenses(expenses):
    """ Prints the expenses and handles it if it has nothing """
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    count = 1
    for expense in expenses:
        print(f"  {count}. {expense['item']} ({expense['category']}):\t ${expense['amount']:.2f}")
        count += 1

def show_total(expenses, tax_percent, budget):
    """ Prints the total or the summary of expenses, including expenses, subtotal, tax, total, grand total, and overbudget """
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = budget < total
    left = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if over_budget:
        print(f"  Over budget by ${(total - budget):.2f}!")
    elif total >= (0.9 * budget):
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")

def main():
    """ The main function for the program, everything is compiled here """
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    print_menu()

    while True:
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")

main()
# Project Installment 6,  Author: Carmen Rianna C. Rebamba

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
    """ Prints the goodbye message and added the Installment message as well"""
    print(f"Goodbye, {name}!")
    print(f"{divider2}\nMade by: Carmen Rianna C. Rebamba | Installment 6\n{divider}")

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

def add_expense(expenses):
    """ Keeps the set of item, amount, and category in record then added into the expenses list """
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    record = {
        "item": item,
        "amount": amount,
        "category": category
    }
    expenses.append(record)
    print(size_message(amount))


def show_expenses(expenses):
    """ Prints the expenses and handles it if it has nothing """
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    count = 1
    for expense in expenses:
        print(f"  {count}. {expense['item']} ({expense['category']}):\t ${expense['amount']}")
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
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")

    if over_budget:
        print(f"  Over budget by ${total - budget}!")
    elif total >= (0.9 * budget):
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")

def main():
    """ The main function for the program, everything is compiled here """
    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    expenses = []

    print_menu()

    while True:
        choice = input("Choose 1-4: ")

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
            print("Please choose 1, 2, 3 or 4.")

main()

import json


def ask_positive(question):
    while True:
        try:
            number = float(input(question))
            if number > 0:
                return number
            print("Value must be greater than zero.")
        except ValueError:
            print("Please type a number, like 150 or 150.5.")


def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_expenses(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)


def add_expense(expenses):
    title = input("Expense title: ")
    amount = ask_positive("Amount: ")

    expenses.append({
        "title": title,
        "amount": amount
    })

    save_expenses(expenses)
    print("Expense added!")


def show_expenses(expenses):
    if not expenses:
        print("You haven't added any expenses yet.")
    else:
        for number, expense in enumerate(expenses, start=1):
            print(
                f"{number}. {expense['title']} - "
                f"Rs {expense['amount']}"
            )


def total_spent(expenses):
    spent = 0

    for expense in expenses:
        spent += expense["amount"]

    return spent


def show_summary(expenses, budget):
    spent = total_spent(expenses)
    remaining = budget - spent

    print(f"Amount spent: Rs {spent}")

    if remaining >= 0:
        print(f"Remaining budget: Rs {remaining}")
    else:
        print("You have used more money than your budget.")


def search_expenses(expenses):
    search = input("What are you looking for? ").lower()
    found = False

    for expense in expenses:
        if search in expense["title"].lower():
            print("Result found:")
            print(
                f"{expense['title']} - "
                f"Rs {expense['amount']}"
            )
            found = True

    if not found:
        print("No match found.")


def main():
    budget = ask_positive("What is your budget amount? ")
    expenses = load_expenses()

    while True:
        print("\n1. Add expense")
        print("2. View expenses")
        print("3. Show budget")
        print("4. Search expenses")
        print("5. Quit")

        choice = input("Choose: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_summary(expenses, budget)

        elif choice == "4":
            search_expenses(expenses)

        elif choice == "5":
            break

        else:
            print("Invalid choice.")


main()

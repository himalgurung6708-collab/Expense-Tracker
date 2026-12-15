import json


def show_expenses(expenses):
    if not expenses:
        print("You haven't added any expenses yet. ")
    else:
        for number, expense in enumerate(expenses, start=1):
            print(f"{number}. {expense['title']} - Rs {expense['amount']}")


budget = float(input("What is your budget amount? "))

try:
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
except FileNotFoundError:
    expenses = []

while True:
    print("\n1. Add expense")
    print("2. View expenses")
    print("3. Show budget")
    print("4. Quit")
    choice = input("Choose: ")
    if choice == "1":
        title = input("Expense title: ")
        while True:
            try:
                amount = float(input("Amount: "))
                if amount > 0:
                    break
                else:
                    print("Value must be greater than zero. ")
            except ValueError:
                print("Please type a number, like 150 or 150.5. ")
        expense = {"title": title, "amount": amount}
        expenses.append(expense)
        with open("expenses.json", "w") as file:
            json.dump(expenses, file)
        print("Expense added!")

    elif choice == "2":
        show_expenses(expenses)

    elif choice == "3":
        spent = 0
        for expense in expenses:
            spent += expense["amount"]
        remaining = budget - spent
        print(f"Amount spent: Rs {spent}")
        if remaining >= 0:
            print(f"Remaining budget: Rs {remaining}")
        else:
            print("You have used more money than your budget. ")

    elif choice == "4":
        break
    else:
        print("Invalid choice. ")
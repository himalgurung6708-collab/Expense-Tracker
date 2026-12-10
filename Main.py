total = float(input("What is your total amount? "))
expenses = []
while True:
    print("\n1. Add expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Quit")
    choice = input("Choose: ")
    if choice == "1":
        
        title = input("Expense title: ")
        amount = float(input("Amount: "))
        expense = {"title": title, "amount": amount}
        expenses.append(expense)
        print("Expense added!")
        
       
    
    elif choice == "2":
        if not expenses:
            print("You haven't added any expenses yet. ")
        else:
            for number, expense in enumerate(expenses, start=1):
                print(f"{number}. {expense['title']} - Rs {expense['amount']}")
    
    elif choice == "3":
        spent = 0
        for expense in expenses:
            spent += expense["amount"]
        remaining = total - spent
        print(f"Total spent: Rs {spent}")
        print(f"Remaining budget: Rs {remaining}")
    
        

        
        
    elif choice == "4":
        break
    else:
        print("Invalid choice. ")
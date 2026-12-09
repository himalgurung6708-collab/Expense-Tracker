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
        pass
       
    
    elif choice == "2":
        print(expense)
        pass
    elif choice == "3":
        print(total)
        
        pass
    elif choice == "4":
        break
    else:
        print("Invalid choice. ")
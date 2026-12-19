print("======================================")
print("  PERSONAL EXPENSE MANAGEMENT SYSTEM ")
print("======================================")
print()
print()
print("Welcome to your personal expense manager!")
print()


while True:
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View total spending")
    print("4. Filter expenses")
    print("5. Exit")
    print()

    user_choice = input("Enter your choice:")

    if user_choice == "1":
        print("You chose to add an expense.")
    elif user_choice == "2":
        print("You chose to view expenses.")
    elif user_choice == "3":
        print("You chose to view total spending.")
    elif user_choice == "4":
        print("You chose to filter expenses.")
    elif user_choice == "5":
        print("Exiting the program!")
        break
    else:
        print("Invalid choice. Please try again.")
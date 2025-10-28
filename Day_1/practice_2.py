balance=1000
while True:
    print("Please choose an option:")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        print(f"Your current balance is: {balance}")
    elif choice == '2':
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            balance += amount
            print(f"{amount} deposited. New balance: {balance}")
        else:
            print("Please enter a valid amount.")
    elif choice == '3':
        amount = float(input("Enter amount to withdraw: "))
        if amount > balance:
            print("Insufficient funds.")
        elif amount <= 0:
            print("Please enter a valid amount.")
        else:
            balance -= amount
            print(f"{amount} withdrawn. New balance: {balance}")
    elif choice == '4':
        print("EXIT!")
        break
    else:
        print("Invalid choice. Please try again.")
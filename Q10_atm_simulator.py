# ATM Banking Simulator
# Allows balance check, deposit and withdrawal with minimum balance rule

current_balance = 10000
MINIMUM_BALANCE = 500

try:
    while True:
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        user_choice = int(input("Enter your choice: "))

        if user_choice == 1:
            print("Current Balance: ₹", current_balance)

        elif user_choice == 2:
            deposit_amount = float(input("Enter amount to deposit: "))

            if deposit_amount <= 0:
                print("Deposit amount must be positive.")
            else:
                current_balance += deposit_amount
                print("Deposit successful. Updated Balance: ₹", current_balance)

        elif user_choice == 3:
            withdraw_amount = float(input("Enter amount to withdraw: "))

            if withdraw_amount <= 0:
                print("Withdrawal amount must be positive.")
            elif current_balance - withdraw_amount < MINIMUM_BALANCE:
                print("Transaction denied! Minimum balance of ₹500 must remain.")
            else:
                current_balance -= withdraw_amount
                print("Withdrawal successful. Updated Balance: ₹", current_balance)

        elif user_choice == 4:
            print("Thank you for using ATM.")
            break

        else:
            print("Invalid menu choice.")

except ValueError:
    print("Invalid numeric input.")
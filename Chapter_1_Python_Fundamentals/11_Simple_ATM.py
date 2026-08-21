# Simple ATM Program

# Initial account information
pin = "1234"
balance = 5000

entered_pin = input("Enter your 4-digit PIN: ")

if entered_pin == pin:

    menu = input("""
====================================
          Welcome to the ATM
====================================

1. Change PIN
2. Check Account Balance
3. Withdraw Money
4. Deposit Money
5. Exit

Enter your choice (1-5):
""")

    if menu == "1":
        old_pin = input("Enter your current PIN: ")

        if old_pin == pin:
            new_pin = input("Enter your new 4-digit PIN: ")
            confirm_pin = input("Confirm your new PIN: ")

            if new_pin == confirm_pin:
                pin = new_pin
                print("Your PIN has been changed successfully.")
            else:
                print("The new PINs do not match.")

        else:
            print("Incorrect current PIN.")

    elif menu == "2":
        print("Your current account balance is: Rs.", balance)

    elif menu == "3":
        amount = float(input("Enter the amount you want to withdraw: "))

        if amount <= 0:
            print("Please enter a valid amount.")

        elif amount > balance:
            print("Insufficient balance.")

        else:
            balance = balance - amount
            print("Withdrawal successful.")
            print("Please collect your cash.")
            print("Remaining balance: Rs.", balance)

    elif menu == "4":
        amount = float(input("Enter the amount you want to deposit: "))

        if amount <= 0:
            print("Please enter a valid amount.")
        else:
            balance = balance + amount
            print("Deposit successful.")
            print("Amount deposited: Rs.", amount)
            print("Updated account balance: Rs.", balance)

    elif menu == "5":
        print("Thank you for using our ATM.")
        print("Have a great day!")

    else:
        print("Invalid menu choice.")

else:
    print("Incorrect PIN. Access denied.")
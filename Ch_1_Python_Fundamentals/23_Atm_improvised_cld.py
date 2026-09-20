"""
============================================================
                 SIMPLE ATM MANAGEMENT SYSTEM
============================================================
A beginner-friendly, single-file ATM simulation written in
core Python only (no classes, no external libraries, no
database). All data is stored using dictionaries and lists,
and is kept only in memory (it resets when the program ends).
============================================================
"""

# ------------------------------------------------------------
# GLOBAL DATA
# ------------------------------------------------------------
# Every user is stored as a dictionary inside the "users"
# dictionary. Each user has:
#   pin      -> 4 digit PIN (stored as a string for easy checks)
#   balance  -> current balance
#   history  -> list of past transactions (strings)
#   locked   -> True/False, becomes True after 3 wrong PIN tries
# ------------------------------------------------------------
users = {
    "Utsav": {
        "pin": "1234",
        "balance": 1000,
        "history": [],
        "locked": False
    },
    "Ronil": {
        "pin": "2345",
        "balance": 2000,
        "history": [],
        "locked": False
    }
}


# ------------------------------------------------------------
# Print a simple banner/heading with "=" lines around the text.
# Used to keep the CLI screens looking clean and consistent.
# ------------------------------------------------------------
def print_banner(text):
    line = "=" * 40
    print(line)
    print(text.center(40))
    print(line)


# ------------------------------------------------------------
# Print a thin divider line. Used between sections of output.
# ------------------------------------------------------------
def print_divider():
    print("-" * 40)


# ------------------------------------------------------------
# Add a new entry to a user's transaction history.
# Keeps the code DRY since almost every operation needs this.
# ------------------------------------------------------------
def add_history(username, message):
    users[username]["history"].append(message)


# ------------------------------------------------------------
# Ask the user to type an amount and validate it.
# Rules: must be a number, cannot be negative, cannot be zero.
# Returns the amount as a float, or None if invalid.
# ------------------------------------------------------------
def get_valid_amount(prompt_text):
    raw_value = input(prompt_text).strip()

    # Check that the entered value is a valid number
    try:
        amount = float(raw_value)
    except ValueError:
        print("Invalid input! Please enter a numeric amount.")
        return None

    # Amount cannot be zero or negative
    if amount <= 0:
        print("Amount must be greater than zero.")
        return None

    return amount


# ------------------------------------------------------------
# LOGIN FUNCTION
# Asks for username and PIN, checks them against "users".
# Allows a maximum of 3 incorrect PIN attempts, after which
# the account gets locked (locked accounts cannot log in).
# Returns the username on success, or None on failure.
# ------------------------------------------------------------
def login():
    username = input("Enter username: ").strip()

    # Check if the username exists at all
    if username not in users:
        print("Username not found. Please try again.")
        return None

    # Check if the account has already been locked
    if users[username]["locked"]:
        print("This account is LOCKED due to too many failed attempts.")
        print("Please contact the bank for assistance.")
        return None

    attempts_left = 3

    # Give the user up to 3 chances to enter the correct PIN
    while attempts_left > 0:
        entered_pin = input("Enter 4-digit PIN: ").strip()

        if entered_pin == users[username]["pin"]:
            print(f"\nLogin successful. Welcome, {username}!")
            return username
        else:
            attempts_left -= 1
            if attempts_left > 0:
                print(f"Incorrect PIN. Attempts remaining: {attempts_left}")
            else:
                # No attempts left -> lock the account
                users[username]["locked"] = True
                print("Incorrect PIN entered 3 times. Account is now LOCKED.")

    return None


# ------------------------------------------------------------
# BALANCE INQUIRY
# Simply displays the current balance of the logged-in user.
# ------------------------------------------------------------
def balance_inquiry(username):
    print_divider()
    print(f"Available Balance: Rs.{users[username]['balance']:.2f}")
    print_divider()


# ------------------------------------------------------------
# DEPOSIT MONEY
# Asks for an amount, validates it, adds it to the balance,
# and records the transaction in the user's history.
# ------------------------------------------------------------
def deposit_money(username):
    amount = get_valid_amount("Enter amount to deposit: Rs.")
    if amount is None:
        return

    users[username]["balance"] += amount
    add_history(username, f"Deposited Rs.{amount:.2f}")
    print(f"Rs.{amount:.2f} deposited successfully.")
    print(f"New Balance: Rs.{users[username]['balance']:.2f}")


# ------------------------------------------------------------
# WITHDRAW MONEY
# Asks for an amount, validates it, checks that the user has
# enough balance, then deducts it and records the transaction.
# ------------------------------------------------------------
def withdraw_money(username):
    amount = get_valid_amount("Enter amount to withdraw: Rs.")
    if amount is None:
        return

    if amount > users[username]["balance"]:
        print("Insufficient balance! Withdrawal cancelled.")
        return

    users[username]["balance"] -= amount
    add_history(username, f"Withdrawn Rs.{amount:.2f}")
    print(f"Rs.{amount:.2f} withdrawn successfully.")
    print(f"New Balance: Rs.{users[username]['balance']:.2f}")


# ------------------------------------------------------------
# SEND MONEY
# Transfers money from the logged-in user to another existing
# user. Validates the recipient, prevents self-transfer, checks
# the amount, and updates both users' balances and history.
# ------------------------------------------------------------
def send_money(username):
    recipient = input("Enter recipient username: ").strip()

    # Recipient must exist in the system
    if recipient not in users:
        print("Recipient does not exist.")
        return

    # Cannot send money to yourself
    if recipient == username:
        print("You cannot send money to yourself.")
        return

    amount = get_valid_amount("Enter amount to send: Rs.")
    if amount is None:
        return

    # Sender must have enough balance
    if amount > users[username]["balance"]:
        print("Insufficient balance! Transfer cancelled.")
        return

    # Update both balances
    users[username]["balance"] -= amount
    users[recipient]["balance"] += amount

    # Record the transaction for both sender and receiver
    add_history(username, f"Sent Rs.{amount:.2f} to {recipient}")
    add_history(recipient, f"Received Rs.{amount:.2f} from {username}")

    print(f"Rs.{amount:.2f} sent to {recipient} successfully.")
    print(f"New Balance: Rs.{users[username]['balance']:.2f}")


# ------------------------------------------------------------
# TRANSACTION HISTORY
# Displays the full list of transactions for the logged-in
# user. If there is no history yet, informs the user.
# ------------------------------------------------------------
def transaction_history(username):
    history = users[username]["history"]
    print_divider()
    print("Transaction History:")

    if not history:
        print("No transactions yet.")
    else:
        for index, transaction in enumerate(history, start=1):
            print(f"{index}. {transaction}")

    print_divider()


# ------------------------------------------------------------
# MINI STATEMENT
# Displays only the last 5 transactions of the logged-in user.
# ------------------------------------------------------------
def mini_statement(username):
    history = users[username]["history"]
    last_five = history[-5:]  # Get the last 5 entries (or fewer)

    print_divider()
    print("Mini Statement (Last 5 Transactions):")

    if not last_five:
        print("No transactions yet.")
    else:
        for transaction in last_five:
            print(f"- {transaction}")

    print_divider()


# ------------------------------------------------------------
# CHANGE PIN
# Verifies the old PIN, then asks for a new PIN twice to
# confirm it matches, and checks it is exactly 4 digits.
# ------------------------------------------------------------
def change_pin(username):
    old_pin = input("Enter current PIN: ").strip()

    if old_pin != users[username]["pin"]:
        print("Incorrect current PIN. PIN change cancelled.")
        return

    new_pin = input("Enter new 4-digit PIN: ").strip()
    confirm_pin = input("Confirm new PIN: ").strip()

    # New PIN must be exactly 4 digits (numeric only)
    if not (new_pin.isdigit() and len(new_pin) == 4):
        print("Invalid PIN. PIN must be exactly 4 numeric digits.")
        return

    # New PIN and confirmation must match
    if new_pin != confirm_pin:
        print("PINs do not match. PIN change cancelled.")
        return

    users[username]["pin"] = new_pin
    print("PIN changed successfully!")


# ------------------------------------------------------------
# DASHBOARD (MAIN MENU AFTER LOGIN)
# Displays the menu of banking operations and routes the
# user's choice to the correct function. Loops until the
# user chooses to Logout or Exit.
# Returns "logout" or "exit" to tell the main loop what to do.
# ------------------------------------------------------------
def dashboard(username):
    while True:
        print()
        print_banner(f"Welcome {username}")
        print("1. Balance Inquiry")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Send Money")
        print("5. Mini Statement")
        print("6. Transaction History")
        print("7. Change PIN")
        print("8. Logout")
        print("9. Exit")
        print_divider()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            balance_inquiry(username)
        elif choice == "2":
            deposit_money(username)
        elif choice == "3":
            withdraw_money(username)
        elif choice == "4":
            send_money(username)
        elif choice == "5":
            mini_statement(username)
        elif choice == "6":
            transaction_history(username)
        elif choice == "7":
            change_pin(username)
        elif choice == "8":
            print(f"Logging out... Goodbye, {username}!")
            return "logout"
        elif choice == "9":
            print("Thank you for using the ATM. Goodbye!")
            return "exit"
        else:
            print("Invalid choice. Please select a valid option.")


# ------------------------------------------------------------
# MAIN PROGRAM LOOP
# Shows the initial Login/Exit screen. On successful login,
# hands control over to the dashboard. Keeps running until
# the user chooses Exit from either screen.
# ------------------------------------------------------------
def main():
    while True:
        print()
        print_banner("SIMPLE ATM SYSTEM")
        print("1. Login")
        print("2. Exit")
        print_divider()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            logged_in_user = login()
            if logged_in_user is not None:
                result = dashboard(logged_in_user)
                if result == "exit":
                    break
                # If result == "logout", the while loop simply
                # goes back to showing the Login/Exit screen.
        elif choice == "2":
            print("Thank you for visiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 or 2.")


# ------------------------------------------------------------
# ENTRY POINT
# Ensures main() only runs when this file is executed directly.
# ------------------------------------------------------------
if __name__ == "__main__":
    main()
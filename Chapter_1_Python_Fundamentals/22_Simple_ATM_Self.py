'''
#Simple ATM CLI Based
The goal it to build a basic ATM which is functional and should all fulfill the mentioned features

#Features 
1.Login-done
2.Authentication And Password Changing Password
3.DashBoard
4.Send And Receieve Money(It should be updated aftertrasaction) 
5.Balance Inquiry
6.logout

'''

# -----------------------------
# Users
# -----------------------------
user_1 = "Utsav"
user_2 = "Ronil"

pin_1 = 1234
pin_2 = 2345

balance_1 = 10
balance_2 = 20

# -----------------------------
# Authentication
# -----------------------------
def authenticate_user(user):

    # Mistake fixed:
    # Check whether username exists.
    if user != user_1 and user != user_2:
        print("User not found!")
        return

    # -----------------------------
    # User 1
    # -----------------------------
    if user == user_1:

        pin = int(input("Enter your PIN: "))

        # Mistake fixed:
        # Check PIN INSIDE the user block.
        if pin == pin_1:
            print("Welcome Utsav")
            dashboard(user)

        else:
            print("Invalid PIN!")

    # -----------------------------
    # User 2
    # -----------------------------
    elif user == user_2:

        pin = int(input("Enter your PIN: "))

        # Mistake fixed:
        # Check PIN INSIDE the user block.
        if pin == pin_2:
            print("Welcome Ronil")
            dashboard(user)

        else:
            print("Invalid PIN!")


# -----------------------------
# Dashboard
# -----------------------------
def dashboard(user):
    print("\n===== DASHBOARD =====")

    if user == user_1:
        print("Welcome Utsav")
        print("Balance :", balance_1)
        print( 
        '''
1. Send Money
2. Balance Inquiry
3. Deposit Money
4. Logout
        ''')
        input_choice = input("Enter your choice : ")
        if input_choice == "1":
            send_money(user)
        elif input_choice == "2":
            balance_inquiry(user)
        elif input_choice == "3":
            deposit_money(user)
        else:
            logout()

    elif user == user_2:
        print("Welcome Ronil")
        print("Balance :", balance_2)
        print( 
        '''1. Send Money
        2. Balance Inquiry
        3. Deposit Money
        4. Logout''')
        input_choice = input("Enter your choice : ")
        if input_choice == "1":
            send_money(user)
        elif input_choice == "2":
            balance_inquiry(user)
        elif input_choice == "3":
            deposit_money(user)
        else:
            logout()
        
#-------------------------------
#Send Money
#-------------------------------
def send_money(user):
    global balance_1, balance_2
    if user == user_1:
        amount = float(input("Enter the amount you want to send: "))
        recipient = input("Enter the recipient's username: ")

        if recipient == user_2:
            if amount <= balance_1:

                balance_1 -= amount
                balance_2 += amount
                print(f"Successfully sent Rs. {amount} to {recipient}.")
                print(f"Your new balance is: Rs. {balance_1}")
            else:
                print("Insufficient balance.")
        else:
            print("Recipient not found.")

    elif user == user_2:
        amount = float(input("Enter the amount you want to send: "))
        recipient = input("Enter the recipient's username: ")

        if recipient == user_1:
            if amount <= balance_2:
                
                balance_2 -= amount
                balance_1 += amount
                print(f"Successfully sent Rs. {amount} to {recipient}.")
                print(f"Your new balance is: Rs. {balance_2}")
            else:
                print("Insufficient balance.")
        else:
            print("Recipient not found.")

#-------------------------------
#Balance Inquiry    
#-------------------------------
def balance_inquiry(user):
    if user == user_1:
        print(f"Your current balance is: Rs. {balance_1}")
    elif user == user_2:
        print(f"Your current balance is: Rs. {balance_2}")  

#-------------------------------
#Deposit Money  
#-------------------------------
def deposit_money(user):
    global balance_1, balance_2
    amount = float(input("Enter the amount you want to deposit: "))

    if amount <= 0:
        print("Please enter a valid amount.")
    else:
        if user == user_1:
            balance_1 += amount
            print(f"Successfully deposited Rs. {amount}.")
            print(f"Your new balance is: Rs. {balance_1}")
        elif user == user_2:
            balance_2 += amount
            print(f"Successfully deposited Rs. {amount}.")
            print(f"Your new balance is: Rs. {balance_2}")

#-------------------------------
#logout function
#-------------------------------
def logout():
    print("Logging out...")
    return

# -----------------------------
# Main Program
# -----------------------------
user = input("Enter your username: ")

# Mistake fixed:
# Authenticate first.
authenticate_user(user)
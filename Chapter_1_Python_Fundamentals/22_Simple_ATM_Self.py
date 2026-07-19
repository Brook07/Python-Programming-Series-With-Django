'''
#Simple ATM CLI Based
The goal it to build a basic ATM which is functional and should all fulfill the mentioned features

#Features 
1.Login
2.Authentication And Password Changing Password
3.DashBoard
4.Send And Receieve Money(It should be updated aftertrasaction) 
5.Balance Inquiry
6.logout

'''

user_1 = "Utsav"
user_2 = "Ronil"

pin_1 = 1234
pin_2 = 2345

balance_1 = 10000
balance_2 = 20000

#takes the user input for username and pin
user = input("Enter your username : ")

def authenticate_user(user):         
    while user != user_1 and user != user_2:
        print("User not found !")
    else:
        if user == user_1:
            pin = int(input("Enter your pin : "))
        elif pin == pin_1:
            print("Welcome Utsav")
            dashboard(user_1)
        if user == user_2:
            pin = int(input("Enter your pin : "))
        elif pin == pin_2:
            print("Welcome Ronil")
            dashboard(user_2)
        else: 
            print("Invalid Pin !")

def dashboard(user):
    if user == user_1:
        print("Your Balance is : ", balance_1)
    elif user == user_2:
        print("Your Balance is : ", balance_2)
    print("Welcome to the Dashboard")
    
dashboard(user) 
authenticate_user(user)

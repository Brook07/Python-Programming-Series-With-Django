class Atm:
    #__init__ is the constructor method that initializes the attributes of the class
    def  __init__(self):
        self.balance = 5000
        self.pin = '1234'

    def menu(self): #self means current object of the class
        user_input = input('''
        Welcome to the ATM
        1. Change Pin
        2. Check Balance
        3. Withdraw
        4. Deposit
        5. Exit
        Enter your choice: ''')

        
        if user_input == '1':
            self.change_pin()
        elif user_input == '2':
            self.check_balance()
        elif user_input == '3':
            self.withdraw()
        elif user_input == '4':
            self.deposit()
        elif user_input == '5':
            exit()

    def change_pin(self):
        previous_pin = input('Enter your previous pin: ')
        if previous_pin != self.pin:
            print('Incorrect pin!')
        else:
            self.pin = input('Enter a new pin:')
            print('Pin changed successfully!')
        self.menu() #calling the menu method of the class Atm

    def check_balance(self):
        entered_pin = input('Enter your pin: ') 
        if entered_pin == self.pin:
            print(f'Your balance is: {self.balance}')
        else:
            print('Incorrect pin!')
        self.menu() #calling the menu method of the class Atm

    def withdraw(self):
        entered_pin = input('Enter your pin: ')
        if entered_pin == self.pin:
            amount = int(input('Enter the amount to withdraw: '))
            if amount <= self.balance:
                self.balance -= amount
                print(f'Withdrawal successful! Your new balance is: {self.balance}')
            else:
                print('Insufficient balance!')
        else:
            print('Incorrect pin!')
        self.menu() #calling the menu method of the class Atm

    def deposit(self):
        entered_pin = input('Enter your pin: ')
        if entered_pin == self.pin:
            amount = int(input('Enter the amount to deposit: '))
            self.balance += amount
            print(f'Deposit successful! Your new balance is: {self.balance}')
        else:
            print('Incorrect pin!')
        self.menu() #calling the menu method of the class Atm

#creating an object of the class Atm
obj1 = Atm() #creating another object of the class Atm
obj1.menu() #calling the menu method of the class Atm   

obj2 = Atm() #creating another object of the class Atm
obj2.menu() #calling the menu method of the class Atm
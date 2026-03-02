# ===============================
# Encapsulation Example
# Account class stores user data
# ===============================

class Account:
    def __init__(self, acc_no, pin, balance):
        # constructor initializes object state
        self.acc_no = acc_no
        self.__pin = pin        # private variable (encapsulation)
        self.__balance = balance  # private balance

    def check_pin(self, entered_pin):
        # compare entered pin with stored pin
        return self.__pin == entered_pin

    def get_balance(self):
        # controlled access to private balance
        return self.__balance

    def deposit(self, amount):
        # validate amount before depositing
        if amount > 0:
            self.__balance += amount
            return True
        return False

    def withdraw(self, amount):
        # check if amount is positive and enough balance available
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            return True
        return False


# ===============================
# Abstraction
# ATM class hides internal logic
# ===============================

class ATM:
    def __init__(self, account):
        # ATM has-a Account (composition)
        self.account = account

    def start(self):
        # take pin input with error handling
        try:
            entered_pin = int(input("Enter PIN: "))
        except ValueError:
            print("Invalid PIN format")
            return

        # authenticate user
        if self.account.check_pin(entered_pin):
            print("Login Successful")
            self.menu()
        else:
            print("Wrong PIN")

    def menu(self):
        # loop until user exits
        while True:
            # show user options
            print("\n--- ATM Menu ---")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")

            try:
                choice = int(input("Choose option: "))
            except ValueError:
                print("Please enter a valid number")
                continue

            # Polymorphism style behavior (same menu, different action)
            if choice == 1:
                print("Balance:", self.account.get_balance())

            elif choice == 2:
                try:
                    amount = int(input("Enter amount to deposit: "))
                    if self.account.deposit(amount):
                        print("Money Deposited Successfully")
                        print("New Balance:", self.account.get_balance())
                    else:
                        print("Invalid amount. Please enter a positive number.")
                except ValueError:
                    print("Please enter a valid amount")

            elif choice == 3:
                try:
                    amount = int(input("Enter amount to withdraw: "))
                    if self.account.withdraw(amount):
                        print("Please collect cash")
                        print("Remaining Balance:", self.account.get_balance())
                    else:
                        print("Insufficient Balance or Invalid Amount")
                except ValueError:
                    print("Please enter a valid amount")

            elif choice == 4:
                print("Thank you for using ATM. Goodbye!")
                break

            else:
                print("Invalid Choice")


# ===============================
# Main Program
# ===============================

# create account object (object creation)
user_account = Account(1234, 1111, 5000)

# create ATM object and pass account (composition)
atm_machine = ATM(user_account)

# start ATM
atm_machine.start()
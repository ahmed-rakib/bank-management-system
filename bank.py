class BankAccount:

    def __init__(self, account_no, holder_name, balance, pin):
        self.account_no = account_no
        self.holder_name = holder_name
        self.__balance = balance
        self.__pin = pin

    # Verify PIN
    def verify_pin(self, pin):
        return self.__pin == pin

    # Deposit Money
    def deposit(self, amount, pin):

        if not self.verify_pin(pin):
            print("Incorrect PIN!")
            return

        if amount <= 0:
            print("Invalid deposit amount!")
            return

        self.__balance += amount
        print(f"{amount} TK deposited successfully.")

    # Withdraw Money
    def withdraw(self, amount, pin):

        if not self.verify_pin(pin):
            print("Incorrect PIN!")
            return

        if amount <= 0:
            print("Invalid withdraw amount!")
            return

        if amount > self.__balance:
            print("Insufficient Balance!")
            return

        self.__balance -= amount
        print(f"{amount} TK withdrawn successfully.")

    # Show Balance
    def get_balance(self, pin):

        if not self.verify_pin(pin):
            print("Incorrect PIN!")
            return

        return self.__balance

    # Change PIN
    def change_pin(self, old_pin, new_pin):

        if not self.verify_pin(old_pin):
            print("Old PIN is incorrect!")
            return

        if len(str(new_pin)) != 4:
            print("PIN must be exactly 4 digits!")
            return

        self.__pin = new_pin
        print("PIN changed successfully.")

    # Account Information
    def account_info(self):

        print("\n========== Account Information ==========")
        print(f"Account Number : {self.account_no}")
        print(f"Account Holder : {self.holder_name}")



# Main Program
account = BankAccount(
    account_no=1001,
    holder_name="Rakib",
    balance=5000,
    pin=1234
)

while True:

    print("\n========= ATM MENU =========")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Change PIN")
    print("5. Account Information")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        pin = int(input("Enter PIN: "))
        amount = float(input("Enter Deposit Amount: "))
        account.deposit(amount, pin)

    elif choice == "2":

        pin = int(input("Enter PIN: "))
        amount = float(input("Enter Withdraw Amount: "))
        account.withdraw(amount, pin)

    elif choice == "3":

        pin = int(input("Enter PIN: "))
        balance = account.get_balance(pin)

        if balance is not None:
            print(f"Current Balance: {balance} TK")

    elif choice == "4":

        old_pin = int(input("Enter Old PIN: "))
        new_pin = int(input("Enter New PIN (4 digits): "))
        account.change_pin(old_pin, new_pin)

    elif choice == "5":

        account.account_info()

    elif choice == "6":

        print("Thank you for using our ATM.")
        break

    else:

        print("Invalid Choice!")
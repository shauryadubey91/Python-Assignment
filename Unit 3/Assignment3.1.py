# Name: SAURYA DUBEY
# Roll Number: RU-25-11318
# Unit: 3
# Question Number: 3.1
# Program Name:  Multi-Account Banking Application


class BankAccount:

    # Class Variables
    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, name, account_no, balance):

        self.name = name
        self._account_no = account_no
        self.__balance = balance

        self.transaction_history = []

        BankAccount.total_accounts += 1

        self.transaction_history.append(
            f"Account Created with Balance: {balance}"
        )

    # Static Method
    @staticmethod
    def validate_account(account_no):

        return account_no.isdigit() and len(account_no) == 10

    # Deposit Method
    def deposit(self, amount):

        if amount <= 0:
            print("Invalid Deposit Amount!")
            return

        self.__balance += amount

        self.transaction_history.append(
            f"Deposited: {amount}"
        )

        print("Amount Deposited Successfully!")

    # Withdraw Method
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid Amount!")
            return

        if amount > self.__balance:
            print("Insufficient Balance!")
            return

        self.__balance -= amount

        self.transaction_history.append(
            f"Withdrawn: {amount}"
        )

        print("Withdrawal Successful!")

    # Check Balance
    def check_balance(self):

        print("Account Holder:", self.name)
        print("Account Number:", self._account_no)
        print("Available Balance:", self.__balance)

    # Transfer Method
    def transfer(self, receiver, amount):

        if amount <= 0:
            print("Invalid Transfer Amount!")
            return

        if amount > self.__balance:
            print("Insufficient Balance!")
            return

        self.__balance -= amount
        receiver.__balance += amount

        self.transaction_history.append(
            f"Transferred: {amount} to {receiver.name}"
        )

        receiver.transaction_history.append(
            f"Received: {amount} from {self.name}"
        )

        print("Transfer Successful!")

    # Class Method
    @classmethod
    def update_interest_rate(cls, rate):

        if rate < 0:
            print("Invalid Interest Rate!")
            return

        cls.interest_rate = rate

        print("Interest Rate Updated Successfully!")

    # Display Account Details
    def display_details(self):

        print("\n===== ACCOUNT DETAILS =====")

        print("Name:", self.name)
        print("Account Number:", self._account_no)
        print("Balance:", self.__balance)
        print("Interest Rate:", BankAccount.interest_rate)

    # Transaction History
    def show_history(self):

        print("\n===== TRANSACTION HISTORY =====")

        for transaction in self.transaction_history:
            print(transaction)


# Main Program

accounts = {}

while True:

    print("\n===== BANKING APPLICATION =====")

    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Transfer Money")
    print("6. Display Account Details")
    print("7. Update Interest Rate")
    print("8. Transaction History")
    print("9. Total Accounts")
    print("10. Exit")

    try:

        choice = int(input("Enter Your Choice: "))

        if choice == 1:

            name = input("Enter Account Holder Name: ")

            account_no = input("Enter 10 Digit Account Number: ")

            if not BankAccount.validate_account(account_no):
                print("Invalid Account Number!")
                continue

            if account_no in accounts:
                print("Account Already Exists!")
                continue

            balance = float(input("Enter Initial Balance: "))

            if balance < 0:
                print("Balance cannot be negative!")
                continue

            accounts[account_no] = BankAccount(
                name, account_no, balance
            )

            print("Account Created Successfully!")

        elif choice == 2:

            account_no = input("Enter Account Number: ")

            if account_no in accounts:

                amount = float(input("Enter Deposit Amount: "))

                accounts[account_no].deposit(amount)

            else:
                print("Account Not Found!")

        elif choice == 3:

            account_no = input("Enter Account Number: ")

            if account_no in accounts:

                amount = float(input("Enter Withdraw Amount: "))

                accounts[account_no].withdraw(amount)

            else:
                print("Account Not Found!")

        elif choice == 4:

            account_no = input("Enter Account Number: ")

            if account_no in accounts:
                accounts[account_no].check_balance()

            else:
                print("Account Not Found!")

        elif choice == 5:

            sender = input("Enter Sender Account Number: ")

            receiver = input("Enter Receiver Account Number: ")

            if sender in accounts and receiver in accounts:

                if sender == receiver:
                    print("Cannot transfer to same account!")

                else:
                    amount = float(input("Enter Transfer Amount: "))

                    accounts[sender].transfer(
                        accounts[receiver], amount
                    )

            else:
                print("Invalid Account Details!")

        elif choice == 6:

            account_no = input("Enter Account Number: ")

            if account_no in accounts:
                accounts[account_no].display_details()

            else:
                print("Account Not Found!")

        elif choice == 7:

            rate = float(input("Enter New Interest Rate: "))

            BankAccount.update_interest_rate(rate)

        elif choice == 8:

            account_no = input("Enter Account Number: ")

            if account_no in accounts:
                accounts[account_no].show_history()

            else:
                print("Account Not Found!")

        elif choice == 9:

            print("Total Bank Accounts:",
                  BankAccount.total_accounts)

        elif choice == 10:

            print("Thank You for Using Banking Application!")
            break

        else:
            print("Invalid Choice!")

    except ValueError:
        print("Please Enter Valid Numeric Input!")